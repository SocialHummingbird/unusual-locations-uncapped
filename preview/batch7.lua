-- The second group of worldwide discoveries. Only plain keys and numbers go
-- in the save. Storms and released mirror hosts outlive their original slots.
do
    local current = batch.current
    local kinds = {footprint=true, pocket=true, derby=true, glass=true, strongbox=true,
                   colours=true, sawbones=true, altar=true, ribs=true, chains=true}
    local army = {
        footprint={{"ulu_stamp_charge",1}}, tracks={{"ulu_stamp3_charge",1}},
        pocket={{"wh_main_effect_force_all_campaign_replenishment_rate",-20}},
        rewound={{"wh_main_effect_force_all_campaign_replenishment_rate",30}},
        glass={{ambush,20},{stealth,2,lord_scope},{"wh3_main_effect_winds_of_magic_pool_cap",10}},
        colours={{"wh_main_effect_force_stat_leadership_defending",10}},
        sawbones={{"wh_main_effect_force_all_campaign_replenishment_rate",20}},
        altar={{"wh_main_effect_force_stat_leadership",10}},
        bones={{"ulu_chain_charge",1}},
        chains={{"ulu_bolt_charge",1},{"wh3_main_effect_winds_of_magic_pool_cap",15}},
        gales={{"wh_main_effect_force_stat_range",-40},{"wh2_dlc16_effect_move_speed_flying",-30}},
        study={{"wh3_dlc20_effect_xp_gain_all_units",200}},
        watch={{"wh3_dlc20_effect_xp_gain_all_units",150}},
        ribguard={{"wh_main_effect_force_stat_armour_defending",40}},
    }
    local function toggle(mf, key, on)
        local id="ulu_seven_"..key
        if on and not mf:has_effect_bundle(id) then
            local bundle=cm:create_new_custom_effect_bundle(id)
            bundle:set_duration(0)
            for _,row in ipairs(army[key]) do bundle:add_effect(row[1],row[3] or "force_to_force_own",row[2]) end
            cm:apply_custom_effect_bundle_to_force(bundle,mf)
        elseif not on and mf:has_effect_bundle(id) then
            cm:remove_effect_bundle_from_force(id,mf:command_queue_index())
        end
    end
    local function bonuses(mf,r,name,garrison)
        local want={}
        if r then
            for _,s in pairs(state().sites) do
                if s.province==r:province_name() and active(s) then
                    local k=s.phase
                    if k=="chains" then want.gales=true end
                    if k=="bones" then want.bones=true end
                    if s.owner==name then
                        if k=="pocket" and s.key==r:name() then want.study=true end
                        if k=="colours" and garrison and s.key==r:name() then want.watch=true end
                        if s.kind=="ribs" and garrison and s.key==r:name() then want.ribguard=true end
                        if k=="footsie" then k="tracks" elseif k=="goatshrine" then k="altar" end
                        if army[k] then want[k]=true end
                    end
                end
            end
        end
        for key in pairs(army) do toggle(mf,key,want[key]) end
    end
    function seventh.refresh(c)
        if not state().worldwide then return end
        bonuses(c:military_force(),c:has_region() and c:region(),c:faction():name(),c:in_settlement())
    end
    local function refresh(r)
        if not r or r:is_null_interface() then return end
        refresh_province(r)
        each(r:province():regions(),function(q)
            if q:is_abandoned() then return end
            local g=q:garrison_residence():armed_citizenry_army()
            if g and not g:is_null_interface() then bonuses(g,q,q:owning_faction():name(),true) end
        end)
    end
    function seventh.remove(s)
        if not kinds[s.kind] then return end
        if s.kind=="colours" then cm:remove_effect_bundle_from_region("ulu_seven_standard",s.key) end
        if s.kind=="altar" and s.issued and not s.consumed then seventh.take(s) end
        refresh(cm:get_region(s.key))
    end
    local function change(s,r,k)
        if s.phase==k then return true end
        if not transform(s,k) then return false end
        refresh(r)
        return true
    end
    local function buildings(r)
        local out={}
        each(r:slot_list(),function(slot)
            if slot:has_building() then out[#out+1]=slot end
        end)
        return out
    end
    local function damage_slot(r,slot,n)
        local b=slot:building()
        cm:instant_set_building_health_percent(r:name(),b:name(),math.max(0,b:percent_health()-n))
    end
    local function punish(mf,amount)
        each(mf:unit_list(),function(u)
            local hp=u:percentage_proportion_of_full_strength()
            local left=math.max(u:uses_hitpoints_in_campaign() and 1 or hp*0.501,hp-amount)
            if left<hp then cm:set_unit_hp_to_unary_of_maximum(u,left/100) end
        end)
    end
    function seventh.stamp(s,r,roll)
        if s.phase~="footprint" or roll>4 then return end
        local list=buildings(r)
        local mork=roll==1
        local ruin=list[1] and seventh.ruins[list[1]:building():name()]
        if not change(s,r,mork and "footsie" or "tracks") then return end
        if mork then
            for i=#list,2,-1 do
                cm:instantly_dismantle_building_in_region(list[i])
                -- Unique ports can be indestructible. Wreck the building in place.
                if list[i]:has_building() then damage_slot(r,list[i],100) end
            end
            if ruin then cm:instantly_upgrade_building_in_region(list[1],ruin)
            elseif list[1] then damage_slot(r,list[1],100) end
        else
            for _,slot in ipairs(list) do damage_slot(r,slot,50) end
        end
        each(r:characters_in_region(),function(c)
            if cm:char_is_general_with_army(c) then punish(c:military_force(),25) end
        end)
        incident(r,s.phase)
    end
    local function time(s,r)
        change(s,r,cm:random_number(2)==1 and "pocket" or "rewound")
    end
    local function wind(r)
        return cm:get_winds_of_magic_in_area_for_region(r)
    end
    function seventh.release(s,r,turn)
        if s.phase~="chains" or wind(r)<4 then return end
        if not change(s,r,"unchained") then return end
        local data=state()
        data.storms=data.storms or {}
        data.storms[s.province]={region=s.key,until_turn=turn+10,seen={}}
        incident(r,"broken")
        seventh.storms(turn)
    end
    function seventh.storms(turn)
        for province,storm in pairs(state().storms or {}) do
            local home=cm:get_region(storm.region)
            local raging=turn<storm.until_turn
            local floor=raging and 5 or 4
            if wind(home)<floor then cm:force_winds_of_magic_change(province,"wom_strength_"..floor) end
            if raging then
                if storm.turn~=turn then storm.turn,storm.seen=turn,{} end
                each(home:province():regions(),function(q)
                    each(q:characters_in_region(),function(c)
                        if cm:char_is_general_with_army(c) then
                            local mf=c:military_force()
                            local id=tostring(mf:command_queue_index())
                            if not storm.seen[id] then
                                storm.seen[id]=true
                                punish(mf,5)
                            end
                        end
                    end)
                end)
            elseif not storm.ended then
                storm.ended=true
                if wind(home)==5 then cm:force_winds_of_magic_change(province,"wom_strength_4") end
            end
        end
    end
    local function token(c)
        return tostring(c:family_member():command_queue_index())
    end
    seventh.token=token
    local function inside(c,s)
        return c:has_region() and c:region():province_name()==s.province
    end
    function seventh.start(s,r)
        if not kinds[s.kind] then return end
        state().worldwide=true
        s.province=r:province_name()
        if s.kind=="derby" then s.due=s.started+5
        elseif s.kind=="pocket" then
            s.present={}
            each(r:owning_faction():character_list(),function(c)
                if inside(c,s) then s.present[token(c)]=true end
            end)
            time(s,r)
        elseif s.kind=="glass" then s.reserve={}
        elseif s.kind=="chains" then seventh.release(s,r,s.started)
        elseif s.kind=="sawbones" then s.patients={} end
        refresh(r)
    end
    local function caster(s,r,c)
        local visiting=inside(c,s)
        local group={c}
        if c:has_military_force() then
            group={}
            each(c:military_force():character_list(),function(a) group[#group+1]=a end)
        end
        local winner
        for _,a in ipairs(group) do
            local id=token(a)
            if visiting and not s.present[id] and a:is_caster() and not a:is_wounded() then
                local general=cm:char_is_general_with_army(a)
                if not winner or a:rank()>winner.rank or a:rank()==winner.rank and
                    ((general and not winner.general) or (general==winner.general and tonumber(id)<tonumber(winner.id))) then
                    winner={id=id,c=a,rank=a:rank(),general=general}
                end
            end
            s.present[id]=visiting or nil
        end
        if not winner or not close(s) then return end
        local lookup=cm:char_lookup_str(winner.c)
        cm:force_add_trait(lookup,"ulu_outside",true,1)
        state().outside=state().outside or {}
        state().outside[winner.id]=s.owner
        cm:wound_character(lookup,5)
        incident(r,"collapse")
    end
    function seventh.arrive(c)
        if not state().worldwide then return end
        local s,r=current("pocket")
        if s and c:faction():name()==s.owner then caster(s,r,c) end
        if not c:has_region() or not cm:char_is_general_with_army(c) or not c:in_settlement() then return end
        local site=state().sites[c:region():name()]
        if site and site.owner==c:faction():name() and active(site) then
            if site.phase=="ribs" and not site.decided then offer(site,c:region(),"ribs")
            elseif site.phase=="altar" then seventh.issue(site,c:region(),c) end
        end
    end
    function seventh.tick(s,r,turn)
        if not kinds[s.kind] then return end
        if s.phase=="footprint" then seventh.stamp(s,r,cm:random_number(100))
        elseif s.kind=="pocket" then time(s,r)
        elseif s.kind=="derby" and s.phase~="circuit" and turn>=s.due then
            local slots=buildings(r)
            if #slots>0 then damage_slot(r,slots[cm:random_number(#slots)],25) end
            s.due=turn+5
            s.count=s.count+1
            if s.count==3 and s.phase=="derby" then offer(s,r,"derby") end
        elseif s.phase=="chains" then seventh.release(s,r,turn)
        elseif s.phase=="glass" then seventh.spawn(s,r,turn)
        elseif s.phase=="altar" and s.issued then seventh.bearer(s,r) end
    end
    function seventh.begin(f,turn)
        if not state().worldwide then return end
        seventh.storms(turn)
        if f:is_human() then
            seventh.recover(f)
            seventh.officer(f)
            local s,r=current("chains")
            if s then seventh.release(s,r,turn) end
        end
    end
    function seventh.finish(f)
        if not state().worldwide or not f:is_human() then return end
        seventh.recover(f)
        local s,r=current("glass")
        if s and s.owner==f:name() then
            each(r:characters_in_region(),function(c)
                if c:faction():name()==s.owner and cm:char_is_general_with_army(c) and c:in_settlement() then
                    seventh.reflect(s,r,c,cm:turn_number())
                end
            end)
        end
    end
    seventh.choices={derby=true,altar=true,strongbox=true,ribs=true}
    function seventh.choose(s,r,event,choice)
        if s.phase~=event or choice<0 or choice>1 then return false end
        if event=="derby" and s.count>=3 then
            if not change(s,r,choice==0 and "racing" or "circuit") then return false end
            if choice==0 then fourth.award(s) end
        elseif event=="ribs" and not s.decided then
            if choice==1 and not change(s,r,"bones") then return false end
            s.decided=true
        elseif event=="altar" and s.count==6 then return seventh.promote(s,r,choice)
        elseif event=="strongbox" and s.count>=15 then return seventh.box(s,r,choice)
        else return false end
        return true
    end
    function seventh.train(ctx)
        if not state().worldwide then return end
        local unit=ctx:unit()
        if not unit:has_force_commander() then return end
        local c=unit:force_commander()
        if not c:has_region() or unit:military_force():is_armed_citizenry() then return end
        for _,kind in ipairs({"derby","ribs"}) do
            local s=current(kind)
            if s and s.owner==c:faction():name() and inside(c,s) then
                if s.phase=="bones" then batch.upgrade(unit,"ulu_bones")
                elseif kind=="derby" then batch.upgrade(unit,s.phase=="circuit" and "ulu_circuit" or "ulu_derby") end
            end
        end
    end
    function seventh.listen()
        core:add_listener("ulu_mirror_orders","FactionBeginTurnPhaseNormal",true,function(ctx)
            if state().hunters then seventh.pursue(ctx:faction()) end
        end,true)
        core:add_listener("ulu_seven_recruits","UnitTrained",true,seventh.train,true)
        core:add_listener("ulu_seven_rank","CharacterRankUp",true,function(ctx)
            if state().goats then seventh.officer(ctx:character():faction()) end
        end,true)
        seventh.inventory()
    end
end
