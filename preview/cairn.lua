-- The cult belongs to the minor-cult faction. Only an owner's own source
-- can supply its queue. The recruiting slot has no garrison or effects.
do
    local level="ulu_cairn_muster"
    local volunteers="ulu_cairn_volunteers"
    local function ours(m) return m:slot_set_key()==volunteers end

    -- A town can have more than one owner-held manager. Never touch
    -- another slot or remove all managers if one belongs to another system.
    local function find(f,key)
        local found,shared
        each(f:foreign_slot_managers(),function(m)
            if m:region():name()==key then
                if ours(m) then found=m else shared=true end
            end
        end)
        return found,shared
    end
    function third.withdraw(s)
        if not s.muster then return end
        local key=s.muster
        s.muster=nil
        local f=cm:get_faction(s.owner)
        if not f or f:is_null_interface() then return end
        local m,shared=find(f,key)
        if not m then return end
        local r=m:region()
        local slot=m:slots():item_at(0)
        if slot:has_building() then cm:foreign_slot_instantly_dismantle_building(slot) end
        if not shared and find(f,key) then
            cm:remove_faction_foreign_slots_from_region(f:command_queue_index(),r:cqi())
        end
    end

    -- The vanilla Deeps sweep treats every Dwarf-owned foreign manager
    -- as a Deep with a missing entrance. Keep its checks and pass it only
    -- the other managers. No campaign interface or event is changed globally.
    function third.protect_cairn()
        local listeners=core.event_listeners or {}
        -- A new Deep must be the first manager the vanilla construction
        -- callback sees. Reattach our source after it has filled its slots.
        for _,entry in ipairs(listeners.BuildingCompleted or {}) do
            if entry.name=="UnderdeepBuildingCompleted" then
                local original=entry.callback
                entry.callback=function(context)
                    local s=batch.current("cairn")
                    if s and s.muster==context:garrison_residence():region():name() then third.withdraw(s) end
                    return original(context)
                end
                break
            end
        end
        for _,entry in ipairs(listeners.FactionTurnStart or {}) do
            if entry.name=="UnderdeepFactionTurnStart" then
                local original=entry.callback
                entry.callback=function(context)
                    local f=context:faction()
                    -- Even a dismantled slot stays registered if the town
                    -- also contains a Deep. Never let the sweep mistake it
                    -- for a broken entrance and demolish the real building.
                    local managers,found={},false
                    each(f:foreign_slot_managers(),function(m)
                        if ours(m) then found=true else managers[#managers+1]=m end
                    end)
                    if not found then return original(context) end
                    local list={num_items=function() return #managers end,
                        item_at=function(_,i) return managers[i+1] end,
                        is_empty=function() return #managers==0 end}
                    local view={
                        foreign_slot_managers=function() return list end,
                        command_queue_index=function() return f:command_queue_index() end,
                        name=function() return f:name() end,
                        is_null_interface=function() return f:is_null_interface() end,
                        region_list=function() return f:region_list() end,
                    }
                    return original({faction=function() return view end})
                end
                return
            end
        end
    end

    local function native(t)
        local source=false
        each(t:slot_list(),function(slot)
            if slot:has_building() then
                local b=slot:building()
                local key=b:name()
                if (key:match("^wh_main_dwf_slayer_") or key:match("^wh_main_special_great_slayer_shrine"))
                    and b:percent_health()>0 then source=true end
            end
        end)
        return source
    end

    function third.cairn(s,r)
        s.hired=nil
        local f=r:owning_faction()
        local dwarf=f:subculture()==third.dwf
        local source=false
        if dwarf then
            each(r:province():regions(),function(t)
                if not t:is_abandoned() and t:owning_faction():name()==s.owner and native(t) then source=true end
            end)
            -- WH3 counts a force-scoped rank bonus twice on the foreign
            -- queue. The regular provincial source counts it once.
            local scope=source and "region_to_province_own_unseen" or "region_to_force_own_provincewide"
            region_effect(r,"contract",0,{{level,scope,source and 5 or 2.5}})
        elseif r:has_effect_bundle("ulu_contract") then
            cm:remove_effect_bundle_from_region("ulu_contract",s.key)
        end
        if source then third.withdraw(s) return end
        local m=find(f,s.key)
        if not m then
            cm:add_foreign_slot_set_to_region_for_faction(f:command_queue_index(),r:cqi(),volunteers)
            m=find(f,s.key)
        end
        if not m then return end
        local slot=m:slots():item_at(0)
        if not slot:has_building() then cm:foreign_slot_instantly_upgrade_building(slot,level) end
        if slot:building()==level then s.muster=s.key end
    end

    function third.refresh_cairn(r)
        local s,home=batch.current("cairn")
        if s and r:province_name()==home:province_name() then third.cairn(s,home) end
    end

    -- Encampment also offers a foreign building's units in Global and
    -- on enemy ground. Limit the extra offers in the player's panel.
    -- Do not restrict the unit for the faction or alter any queued order.
    local function at_home(s)
        local id=cm:get_campaign_ui_manager():get_char_selected_cqi()
        local c=id and id>0 and cm:get_character_by_cqi(id)
        if not c or c:is_null_interface() or not c:has_region() or c:is_at_sea() then return false end
        local r,home=c:region(),cm:get_region(s.key)
        return c:faction():name()==s.owner and not r:is_abandoned() and r:owning_faction():name()==s.owner
            and home and not home:is_null_interface() and r:province_name()==home:province_name()
    end
    local function independent(f)
        local regions=f:region_list()
        for i=0,regions:num_items()-1 do
            if native(regions:item_at(i)) then return true end
        end
        return false
    end
    local function offers(panel,s,id)
        local row=find_uicomponent(panel,id)
        if not row or not row:VisibleFromRoot() then return end
        local label=find_uicomponent(row,"header_frame","tx_header")
        if not label then return end
        local kind=label:CurrentState()
        if kind~="global" and kind~="foreign_slots" then return end
        local list=find_uicomponent(row,"unit_list","list_box")
        local card=list and find_uicomponent(list,"wh_main_dwf_inf_slayers_recruitable")
        if not card or not card:Visible() then return end
        if kind=="global" then
            -- A shrine in a different province still supplies Global.
            if independent(cm:get_faction(s.owner)) then return end
        elseif at_home(s) then
            if list:ChildCount()==1 then
                local name=common.get_localised_string(volunteers)
                if label:GetStateText()~=name then label:SetStateText(name,"") end
            end
            return
        end
        card:SetVisible(false)
        if list:ChildCount()==1 then row:SetVisible(false) end
    end

    function third.label_cairn(panel)
        local d=cm:get_saved_value(save_key)
        if not (d and d.sites) then return end
        local owner=cm:get_local_faction_name(true)
        for _,s in pairs(d.sites) do
            if s.muster and s.owner==owner then
                offers(panel,s,"global")
                offers(panel,s,"local1")
                offers(panel,s,"local2")
                return
            end
        end
    end
end
