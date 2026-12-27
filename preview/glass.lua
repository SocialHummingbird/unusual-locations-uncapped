-- A force CQI and a region key are the two owner types used by the installed
-- Books of Nagash script. Read them again every turn, including after transfers.
do
    local function closest(c)
        local best
        for i=1,9 do
            local id=cm:get_saved_value("wh2_dlc09_books_of_nagash_"..i)
            local target,region
            if type(id)=="number" then
                local mf=cm:get_military_force_by_cqi(id)
                if mf and not mf:is_null_interface() and mf:has_general() then target=mf:general_character() end
            elseif type(id)=="string" and id~="" then
                region=cm:get_region(id)
                if region and not region:is_null_interface() and not region:is_abandoned() then target=region:settlement() end
            end
            if target then
                local f=region and region:owning_faction() or target:faction()
                local d=(target:logical_position_x()-c:logical_position_x())^2+(target:logical_position_y()-c:logical_position_y())^2
                if f:name()~=c:faction():name() and (not best or d<best.d) then
                    best={d=d,f=f,region=region,char=target,id=id}
                end
            end
        end
        return best
    end
    function seventh.pursue(f)
        local h=(state().hunters or {})[f:name()]
        if not h then return end
        local c=cm:get_character_by_cqi(h.leader)
        if not c or c:is_null_interface() or not c:has_military_force() or
           c:military_force():command_queue_index()~=h.force or c:faction():name()~=f:name() then
            state().hunters[f:name()]=nil
            return
        end
        if c:is_besieging() then return end
        local book=closest(c)
        local lookup="character_cqi:"..h.leader
        if not book then
            h.target=nil
            cm:cai_disable_movement_for_character(lookup)
            return
        end
        h.target=book.id
        if not f:at_war_with(book.f) then cm:force_declare_war(f:name(),book.f:name(),false,false) end
        if not f:at_war_with(book.f) then return end
        -- Use the invasion manager's queued order for a distant force. A
        -- direct attack can be discarded when the target is out of range.
        if h.ordered==cm:turn_number() then return end
        h.ordered=cm:turn_number()
        cm:cai_disable_movement_for_character(lookup)
        cm:enable_movement_for_character(lookup)
        cm:replenish_action_points(lookup)
        if book.region then
            cm:attack_region(lookup,book.id,true)
        elseif not book.char:in_settlement() and cm:character_can_reach_character(c,book.char) then
            -- Queuing alone left both generals idle even inside movement range.
            -- Use the same force identifiers as the campaign forced-battle manager.
            cm:force_attack_of_opportunity(h.force,book.id,false,true)
        else
            cm:attack_queued(lookup,"character_cqi:"..book.char:command_queue_index())
        end
    end
    function seventh.reflect(s,r,c,turn)
        if s.reflected==turn then return end
        s.reflected=turn
        if #s.reserve==19 and not s.commander and not s.released then
            s.commander={subtype=c:character_subtype_key(),rank=c:rank(),due=turn+1}
        end
        local units={}
        each(c:military_force():unit_list(),function(u)
            local k=u:unit_key()
            if seventh.prices[k] then units[#units+1]=k end
        end)
        table.sort(units,function(a,b)
            if seventh.prices[a]==seventh.prices[b] then return a<b end
            return seventh.prices[a]>seventh.prices[b]
        end)
        s.visible={}
        for i=1,math.min(3,#units) do
            local key=units[i]
            s.visible[i]=key
            if s.count<10 then s.count=s.count+1
            elseif #s.reserve<19 then s.reserve[#s.reserve+1]=key end
        end
        seventh.mirrors(s,r)
    end
    function seventh.mirrors(s,r)
        local m=r:foreign_slot_manager_for_faction(owner)
        if m:is_null_interface() then return end
        local slots=m:slots()
        for i=1,math.min(3,slots:num_items()-1) do
            local slot=slots:item_at(i)
            local key=s.visible[i] and "ulu_reflect_"..s.visible[i].."_1" or "ulu_empty_reflection_1"
            if slot:has_building() and slot:building()~=key then cm:foreign_slot_instantly_upgrade_building(slot,key) end
        end
    end
    function seventh.spawn(s,r,turn)
        local a=s.commander
        if s.released or not a or a.due>turn or #s.reserve~=19 or s.attempt==turn then return end
        local host
        for _,k in ipairs({"wh2_dlc13_bst_beastmen_invasion","wh2_dlc17_bst_beastmen_qb4","wh2_dlc17_bst_beastmen_qb5"}) do
            local f=cm:get_faction(k)
            if f and not f:is_null_interface() and f:is_dead() then host=f break end
        end
        if not host then return end
        local x,y=cm:find_valid_spawn_location_for_character_from_settlement(host:name(),s.key,false,true,9)
        if not x or x<0 then return end
        s.attempt=turn
        cm:create_force_with_general(host:name(),table.concat(s.reserve,","),s.key,x,y,"general",a.subtype,
            "","","","",true,function(id)
                local c=cm:get_character_by_cqi(id)
                if not c or c:is_null_interface() or not c:has_military_force() or s.released then return end
                s.released=true
                local data=state()
                data.hunters=data.hunters or {}
                data.hunters[host:name()]={leader=id,force=c:military_force():command_queue_index()}
                cm:change_character_custom_name(c,"The Other General","","","")
                if a.rank>1 then cm:add_agent_experience(cm:char_lookup_str(c),a.rank-1,true) end
                if not host:at_war_with(r:owning_faction()) then cm:force_declare_war(host:name(),s.owner,false,false) end
                incident(r,"mirror")
                -- Issue the first order on the host's own normal movement phase.
                -- It must not initiate a battle mid-turn for the visiting Lord.
            end)
    end
end

-- Count a multiset difference only during the native Salvage operation. No
-- treasury listener, general item-loss listener or saveable pending transaction.
do
    local current=batch.current
    local rare={"wh_main_anc_weapon_giant_blade","wh_main_anc_weapon_sword_of_bloodshed","wh_main_anc_armour_armour_of_destiny"}
    local function pay(r)
        cm:force_add_ancillary(r:owning_faction():faction_leader(),rare[cm:random_number(#rare)],true,true)
    end
    function seventh.salvaged(s,r,n)
        local old=s.count
        s.count=old+n
        for i=old+1,s.count do
            if i<=15 and i%5==0 or s.phase=="feeding" and (i-15)%3==0 then pay(r) end
        end
        if old<15 and s.count>=15 then offer(s,r,"strongbox") end
    end
    function seventh.box(s,r,choice)
        if choice==0 then
            if not close(s) then return false end
            cm:force_add_ancillary(r:owning_faction():faction_leader(),"ulu_lockjaw",true,true)
        else
            if not transform(s,"feeding") then return false end
            for i=18,s.count,3 do pay(r) end
        end
        return true
    end
    local magic={weapon=true,armour=true,talisman=true,enchanted_item=true,arcane_item=true}
    local function tally(items,selected)
        if type(items)~="table" then return end
        local totals,n={},0
        for _,a in ipairs(items) do
            local k=a:Call("AncillaryRecordContext.Key")
            if not k then return end
            if selected and (not magic[a:Call("AncillaryRecordContext.CategoryContext.Key")] or
                not a:Call("IsContextValid(SalvageValue)")) then return end
            totals[k]=(totals[k] or 0)+1
            n=n+1
        end
        return totals,n
    end
    function seventh.confirm(before,selected,after)
        if not before or not after or not selected then return 0 end
        local n=0
        for k,v in pairs(before) do
            if v-(after[k] or 0)~=(selected[k] or 0) then return 0 end
        end
        for k,v in pairs(selected) do if not before[k] then return 0 end n=n+v end
        for k in pairs(after) do if not before[k] then return 0 end end
        return n
    end
    function seventh.inventory()
        local pending
        -- The inventory is still intact when the Salvage button fires.
        -- Equipped items open a second, cancellable confirmation panel.
        local function check(t,final)
            cm:callback(function()
                if pending~=t then return end
                local s,r=current("strongbox")
                if s~=t.s then pending=nil return end
                local f=cco("CcoCampaignFaction",t.id)
                local n=seventh.confirm(t.before,t.chosen,tally(f:Call("AncillaryList")))
                if n>0 or final then pending=nil end
                if n>0 then seventh.salvaged(s,r,n) end
            end,0.25)
        end
        core:add_listener("ulu_receipt","ComponentLClickUp",function(ctx)
            return pending~=nil or ctx.string=="button_salvage"
        end,function(ctx)
            local t=pending
            pending=nil
            if ctx.string=="button_salvage" then
                local s,r=current("strongbox")
                if not s or not cco or s.owner~=cm:get_local_faction_name(true) then return end
                local id=tostring(r:owning_faction():command_queue_index())
                local f=cco("CcoCampaignFaction",id)
                local selected,n=tally(f:Call('Component("global_pool").CurrentSelection.SelectedObjectList'),true)
                if not selected or n==0 then return end
                pending={s=s,id=id,chosen=selected,before=tally(f:Call("AncillaryList"))}
                check(pending,false)
            elseif t and (ctx.string=="button_tick" or ctx.string=="button_ok" or ctx.string=="button_accept") then
                pending=t
                check(t,true)
            end
        end,true)
    end
end
