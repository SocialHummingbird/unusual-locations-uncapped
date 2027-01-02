-- Exercise the packaged campaign listeners with controlled dates and rolls.
-- The live checks in preview/evidence cover the engine-only operations.
local function list(items)
    return {num_items=function() return #items end, item_at=function(_,i) return items[i+1] end}
end
local function yes() return true end
local function no() return false end
local function noop() end
local function check(label, success) assert(success, label) print("PASS  "..label) end
local events, turn, roll, cases, gold, delay, values, spy, lord, world, dialogs, traits, grants, ogre, forces
local function emit(name, context)
    for _,entry in ipairs(events[name] or {}) do
        if entry.test==true or entry.test(context) then entry.fn(context) end
    end
end
local function site(index) return values.ulu_batch_one.sites["town"..index] end
local function register(kind)
    for _,entry in ipairs(MINOR_CULT_LIST) do
        if entry.key=="mc_ulu_"..kind then return entry.cult end
    end
end

local slot_names=dofile('slots.lua')
local seven,restore_sites,training,bells,reconcile_sites
local function setup()
    turn, roll, cases, gold, delay, values, dialogs, traits, grants, events, forces = 21, false, {}, 20000, 10, {}, {}, {}, {}, {}, {}
    local player={name=function() return "test" end, is_null_interface=no, subculture=function()return "wh_main_sc_emp_empire" end,
        command_queue_index=function()return 1 end, is_human=yes, is_factions_turn=yes, treasury=function() return gold end,
        at_war_with=no, culture=function()return "wh_main_emp_empire" end,
        character_list=function()return list({lord,spy}) end, military_force_list=function()return list(forces) end,
        region_list=function() return list(world) end}
    local rogue={name=function()return "wh3_main_rogue_minor_cults" end,command_queue_index=function()return 8 end,is_null_interface=no}
    player.pool={}
    function player:mercenary_pool()return {mercenary_pool_units=function()return list(player.pool)end}end
    world={}
    for i=1,3 do
        local r={key="town"..i,co=-5,owner=player,ruin=false,bundles={},tz=0,vamp=0,hp=100}
        function r:name()return self.key end
        function r:owning_faction()return self.owner end
        function r:is_abandoned()return self.ruin end
        function r:public_order()return self.co end
        function r:has_effect_bundle(key)return self.bundles[key]~=nil end
        function r:cqi()return i end
        function r:province_name()return "province" end
        function r:province()return {regions=function() return list(world) end} end
        function r:characters_in_region()return list({lord,spy}) end
        function r:settlement()return {is_port=yes,port_slot=function()return {has_building=yes,
            building=function()return {percent_health=function()return 100 end} end} end} end
        function r:garrison_residence()
            return {armed_citizenry_army=function()return {is_null_interface=yes} end}
        end
        function r:development_points()return r.surplus or 0 end
        function r:adjacent_region_list()return list({}) end
        function r:foreign_slot_manager_for_faction(who)
            if who=="test" then return r.source or {is_null_interface=yes} end
            return {is_null_interface=function() return not self.slot end, slots=function() return list({
                {region=r,has_building=function()return self.level~=nil end,building=function()return self.level end}}) end}
        end
        function r:slot_list()return list({{has_building=yes,type=function()return "primary" end,building=function()return {
            name=function()return "building" end, percent_health=function()return r.hp end} end}}) end
        r.is_contained_in_region_group,r.is_province_capital,r.is_null_interface=yes,no,no
        world[i]=r
    end
    local function character(index,hero)
        local c={character_subtype_key=function() return "x" end,is_null_interface=no,region=function() return world[index] end,hero=hero,has_region=yes,faction=function() return player end,
            is_embedded_in_military_force=no,has_trait=function(_,k)return traits[k] and traits[k]>0 end,
            trait_points=function(_,k)return traits[k] or 0 end, military_force=function()return forces[1] end}
        c.is_wounded=no
        function c:family_member()
            return {is_null_interface=no,command_queue_index=function()return self.member or (hero and 2 or 1)end}
        end
        function c:trait_level(k)
            local p=traits[k] or 0
            return p==9 and 3 or p==8 and 1 or 0
        end
        return c
    end
    lord,spy=character(1,false),character(1,true)
    lord.in_settlement,lord.is_at_sea,lord.is_caster,spy.is_wounded=no,no,no,no
    forces[1]={unit_list=function()return list({}) end,is_armed_citizenry=no,has_general=yes,general_character=function()return lord end,bundles={},has_effect_bundle=function(self,k)return self.bundles[k]~=nil end,
        command_queue_index=function()return 1 end}
    local callbacks={}
    local timers={}
    core={add_listener=function(_,name,event,test,fn)
        events[event]=events[event] or {}
        table.insert(events[event], {test=test,fn=fn})
    end}
    local function callback(_,fn) callbacks[#callbacks+1]=fn end
    cm={get_saved_value=function(_,key)return values[key]end,set_saved_value=function(_,k,v)values[k]=v end,
        repeat_callback=function(_,fn,delay,name) assert(not timers[name] and delay>0) timers[name]=fn end,
        remove_callback=function(_,name) timers[name]=nil end,
        test_timers=timers,
        add_pre_first_tick_callback=callback,add_post_first_tick_callback=callback,add_loading_game_callback=noop,
        get_faction=function(_,k) return k=="test" and player or rogue end,
        get_region=function(_,k) return world[tonumber(k:match("%d+"))] end,
        turn_number=function() return turn end, model=function(self)return self end, world=function(self)return self end,
        faction_list=function()return list({player}) end,region_manager=function(self)return self end,region_list=function()return list(world) end,
        char_is_general=function(_,c)return not c.hero end,
        char_is_general_with_army=function(_,c)return not c.hero end,char_is_agent=function(_,c)return c.hero end,
        char_lookup_str=function(_,c)return c end,force_add_trait=function(_,c,k,_,n) assert(c==lord) traits[k]=(traits[k] or 0)+n end,
        trigger_incident_with_targets=noop, foreign_slot_set_reveal_to_faction=noop,
        random_percent=function(_,chance) cases[#cases+1]=chance return roll end,
        random_number=function(_,high,low) if low then assert(high==20 and low==10) return delay end return 1 end,
        treasury_mod=function(_,_,n)gold=gold+n end,
        add_ancillary_to_faction=function(_,fac,k)
            assert(fac==player and k=="ulu_quartermasters_ledger")
            grants[k]=(grants[k] or 0)+1
        end,
        trigger_dilemma_with_targets=function(_,_,id) dialogs[#dialogs+1]=id end,
        region_data_at_position=function() return {is_null_interface=no,is_sea=yes,key=function()return "river" end} end,
        find_valid_spawn_location_for_character_from_settlement=function()return 2,4 end,
        create_agent=function(_,_,_,id)grants[id]=(grants[id] or 0)+1 return {is_null_interface=no} end,
        instant_set_building_health_percent=function(_,key,_,n)cm:get_region(key).hp=n end,
        set_public_order_of_province_for_region=function(_,key,n)cm:get_region(key).co=n end,
        change_corruption_in_province_by=function(_,_,_,n)world[1].vamp=world[1].vamp+n end,
        remove_effect_bundle_from_region=function(_,k,region)cm:get_region(region).bundles[k]=nil end,
        remove_effect_bundle_from_force=function(_,k,index)forces[index].bundles[k]=nil end,
        apply_custom_effect_bundle_to_region=function(_,b,r)r.bundles[b.key]=b end,
        apply_custom_effect_bundle_to_force=function(_,b,f)f.bundles[b.key]=b end,
        callback=function(_,fn)fn()end}
    function cm:add_unit_to_faction_mercenary_pool(f,k,_,n)
        table.insert(f.pool,{unit_record=function()return {key=function()return k end} end,n=n})
    end
    function cm:apply_custom_effect_bundle_to_faction(b)player.rights=b end
    function cm:faction_purchase_unit_effect()error("Location training purchased a unit effect")end
    function cm:create_new_custom_effect_bundle(k)
        return {key=k,set_duration=function(b,d)b.duration=d end,add_effect=function(b,k,scope,n)
            if b.key=="ulu_bridge_road" then
                assert((k=="wh2_main_effect_force_enemy_campaign_movement_range" and scope=="region_to_force_enemy" and n==-50)
                    or (k=="wh2_main_effect_force_own_campaign_movement_range" and scope=="region_to_force_own" and n==30))
            end
            if b.key=="ulu_grafts" then
                assert((k=="ulu_grafts" and scope=="faction_to_force_own" and n==-30)
                       or (k=="ulu_lock_rank" and scope=="faction_to_faction_own" and n==9))
            end
            b[k]=n
        end}
    end
    function cm:get_corruption_value_in_region(r,k)
        if k:match("vampiric") then return r.vamp end
        if k:match("tzeentch") then return r.tz end
        return 0
    end
    function player:foreign_slot_managers()
        local managers={}
        for _,rr in ipairs(world) do
            if rr.source then managers[#managers+1]=rr.source end
        end
        return list(managers)
    end
    function cm:foreign_slot_instantly_upgrade_building(slot,key)
        if slot.region then slot.region.level=key else slot.value=key end
    end
    function cm:foreign_slot_instantly_dismantle_building(slot)
        if slot.region then slot.region.level=nil else slot.value=nil end
    end
    function cm:remove_faction_foreign_slots_from_region(id,i)
        if id==1 and world[i].source then world[i].source=nil return end
        world[i].slot=nil
        emit("ForeignSlotManagerRemovedEvent",{owner=function()return rogue end,region=function()return world[i]end})
    end
    function cm:add_foreign_slot_set_to_region_for_faction(id,i,slot)
        local r=world[i]
        if id==1 and slot=="ulu_cairn_volunteers" then
            assert(not r.source)
            local q={has_building=function(v)return v.value~=nil end,building=function(v)return v.value end}
            r.source={region=function()return r end,slot_set_key=function()return slot end,
                is_null_interface=no,slots=function()return list({q})end}
            return
        end
        if r.block then return end
        assert(not r.slot)
        r.slot=slot
        for _,entry in ipairs(MINOR_CULT_LIST) do if entry.cult.slot_key==slot then r.level=entry.key:sub(4).."_1" end end
        r.level="ulu_"..assert(slot_names[slot],slot).."_1"
    end
    function cm:pending_battle()
        return {has_attacker=no,has_defender=no,has_been_fought=yes,region_data=function()return {region=function()return world[1]end} end,
                has_contested_garrison=yes,attacker_won=no,defender_won=no}
    end
    cm.pending_battle_cache_subculture_is_attacker=function()return ogre end
    cm.pending_battle_cache_subculture_is_defender=no
    cm.pending_battle_cache_faction_won_battle=yes
    cm.pending_battle_cache_faction_is_defender=yes
    MINOR_CULT_REGIONS,MINOR_CULT_LIST={},{}
    local pack=assert(io.open("mod.lua"))
    local script=pack:read("*a")
    pack:close()
    seven,restore_sites,training,bells,reconcile_sites=assert(loadstring(script.."\nreturn seventh,restore,batch,fourth,reconcile","@mod.lua"))()
    for _,fn in ipairs(callbacks) do fn() end
    return world[1]
end

local function place(kind, prepare)
    local r=setup()
    if prepare then prepare(r) end
    local cult=register(kind)
    cm:add_foreign_slot_set_to_region_for_faction(8,1,cult.slot_key)
    MINOR_CULT_REGIONS.town1=cult.key
    cult.saved_data.status,cult.saved_data.region_key=1,"town1"
    cult:creation_event("town1",turn)
    return r
end
-- Revalidate a quoted order against the live site, character and treasury.
-- Native Cove construction and AI purchases are covered by the campaign captures.
do
    local coast = "wh2_dlc11_sc_cst_vampire_coast"
    local admiral = {name=function()return "pirate" end, subculture=function()return coast end,
        command_queue_index=function()return 71 end, is_dead=no, is_factions_turn=yes,
        is_human=yes, treasury=function()return gold end, has_effect_bundle=no}
    local sight, cove, occupied, fail, paid, mod = {}, nil, false, false, 0, 300
    local r=place("wreck",function(town)
        function cm:faction_list()
            return list({town.owner,admiral,{is_dead=yes,subculture=admiral.subculture}})
        end
        function cm:apply_effect_bundle_to_region(k,key)self:get_region(key).bundles[k]=true end
        function cm:make_region_visible_in_shroud(name,key)
            assert(name=="pirate")
            sight[key]=(sight[key] or 0)+1
        end
    end)
    check("only living Coast factions receive the whole province",sight.town1==1 and sight.town2==1
          and sight.town3==1 and r:has_effect_bundle("ulu_wreck_harbour"))
    local original=r.foreign_slot_manager_for_faction
    function r:foreign_slot_manager_for_faction(f)
        if f=="pirate" then return cove or {is_null_interface=function()return not occupied end} end
        return original(self,f)
    end
    r.is_untargetable=no
    function r:slot_list()return list({{has_building=yes,building=function()
        return {building_level=function()return 0 end} end}}) end
    local add=cm.add_foreign_slot_set_to_region_for_faction
    function cm:add_foreign_slot_set_to_region_for_faction(id,key,kind)
        if id==8 then return add(self,id,key,kind) end
        assert(id==71 and key==1 and kind=="wh2_dlc11_slot_set_pirate_cove" and not cove)
        if not fail then cove={is_null_interface=no,slot_set_key=function()return kind end,
                               slots=function()return list({1}) end} end
    end
    function cm:get_character_by_cqi(n)return ({[10]=spy,[11]=lord})[n] end
    function spy:command_queue_index()return 10 end
    function lord:command_queue_index()return 11 end
    function spy:character_subtype_key()return "wh2_dlc11_cst_fleet_captain_deep" end
    function spy:bonus_values()return {agent_action_value=function()return mod end} end
    function spy:action_points_remaining_percent()return 100 end
    spy.is_at_sea,spy.performed_action_this_turn,spy.has_effect_bundle,spy.can_reach_settlement=no,no,no,yes
    spy.faction=function()return admiral end
    lord.faction=spy.faction
    function cm:zero_action_points(c)assert(c==spy) paid=paid+1 end
    function cm:apply_effect_bundle_to_character(_,c,d)assert(c==spy and d==15)end
    function cm:apply_effect_bundle_to_faction_province(_,q,d)assert(q==r and d==1)end
    function cm:apply_effect_bundle(_,f,d)assert(f=="pirate" and d==15)end
    function cm:add_agent_experience(c,n)assert(c==spy and n==1000)end
    local function buy(n,how,cost,actor)
        emit("UITrigger",{trigger=function()return "ulu_wreck:"..n..":town1:"..how..":"..cost end,
                          faction_cqi=function()return actor or 71 end})
    end
    local function captain()buy(10,"captain",1700)end
    captain() -- Natural ports keep the ordinary action.
    function r:settlement()return {is_port=no}end
    for _,k in ipairs({"is_wounded","is_at_sea","is_embedded_in_military_force",
                       "performed_action_this_turn","has_effect_bundle"}) do
        spy[k]=yes captain() spy[k]=no
    end
    spy.can_reach_settlement=no captain() spy.can_reach_settlement=yes
    occupied=true captain() occupied=false
    fail=true captain() fail=false
    gold=1699 captain() gold=20000
    mod=500 captain() mod=300
    buy(10,"captain",1700,72)
    buy(10,"captain",1)
    buy(11,"sack",239)
    local owner=r.owner
    r.owner=admiral captain() r.owner=owner
    check("no invalid, stale or failed Cove order spends money or movement",not cove and paid==0 and gold==20000)
    captain() captain()
    check("a paid Captain can establish just one Cove alongside the Wreck",cove and r.level=="ulu_wreck_1"
        and paid==1 and gold==18300)
    cove=nil
    local haul={lord=11,pirate="pirate",turn=turn-1,price=239}
    site(1).haul=haul
    buy(11,"sack",239)
    haul.turn=turn
    buy(10,"sack",239)
    buy(11,"sack",238)
    assert(not cove and gold==18300)
    buy(11,"sack",239)
    check("only the same sacking Lord can spend this turn's spoils",cove and not site(1).haul
          and paid==1 and gold==18061)
    cm:remove_faction_foreign_slots_from_region(8,1)
    check("demolition withdraws port income and preserves the Cove",not r:has_effect_bundle("ulu_wreck_harbour") and cove)
    cove=nil
    captain()
    check("no inland founding after demolition",not cove and paid==1 and gold==18061)
end

local function next_turn(n)
    turn=turn+(n or 1)
    local ctx={faction=function()return world[1].owner end}
    emit("FactionTurnStart",ctx)
    emit("FactionTurnStart",ctx)
end
local function choose(i)
    local key=assert(dialogs[#dialogs])
    local ctx={dilemma=function()return key end,choice=function()return i end,faction=function()return world[1].owner end}
    emit("DilemmaChoiceMadeEvent",ctx)
    emit("DilemmaChoiceMadeEvent",ctx)
end
local function battle()
    emit("PendingBattle")
    emit("BattleCompleted")
    emit("BattleCompleted")
end

local r=setup()
do
    -- Snapshot native recruitment from exactly one site. Multiple town
    -- providers double-count a province modifier in a united province.
    local total=0
    local apply=cm.apply_custom_effect_bundle_to_region
    function cm:apply_custom_effect_bundle_to_region(bundle,where)
        assert(where==r)
        total=total+1
        apply(self,bundle,where)
    end
    local previous=cm.create_new_custom_effect_bundle
    function cm:create_new_custom_effect_bundle(k)
        local value=previous(self,k)
        local insert=value.add_effect
        function value:add_effect(effect,scope,n)
            assert(scope=="region_to_province_own_unseen" and not self[effect])
            insert(self,effect,scope,n)
        end
        return value
    end
    for phase,stats in pairs(training.orders)do
        local s={key=r:name(),phase=phase}
        training.train_here(s,r)
        training.train_here(s,r)
        local source="ulu_training_"..phase
        local b=assert(r.bundles[source])
        assert(b.duration==0)
        for _,row in ipairs(stats)do assert(b[row[1]]==row[2]) end
        training.stop_training(s)
        assert(not r.bundles[source])
    end
    check("one source per training branch survives refresh and is removed on closure",total==13)
end
do
    -- Keep recruitment separate from ownership and character movement.
    -- The existing campaign listeners and story tests exercise each trigger.
    r=place("coach")
    local s=site(1)
    local outside=world[3]
    outside.province_name=function()return "elsewhere" end
    local previous=training.current
    local function active(kind,phase)
        s.kind,s.phase=kind,phase
        r.level="ulu_"..phase.."_1"
        function training.current(key)
            if key==kind then return s,r end
        end
    end
    active("coach","remains")
    training.teach(lord)
    training.teach(spy)
    assert(not next(traits))
    local earned={}
    function cm:force_add_trait(c,k,show,n)
        assert(show and n==1 and not earned[c.member])
        earned[c.member]=k
    end
    local serial=10
    for _,lesson in ipairs(training.lessons)do
        active(lesson.kind,lesson.phase)
        for _,c in ipairs({lord,spy})do
            local expected=lesson[c.hero and "hero" or "lord"]
            serial=serial+1
            c.member=serial
            c.region=function()return outside end
            training.teach(c)
            c.region=function()return world[2] end
            training.teach(c)
            assert(not earned[serial])
            serial=serial+1
            c.member=serial
            local owner=s.owner
            s.owner="enemy"
            training.teach(c)
            s.owner=owner
            training.teach(c)
            assert(not earned[serial])
            serial=serial+1
            c.member=serial
            training.teach(c)
            training.teach(c)
            assert(earned[serial]==expected,lesson.kind.." "..lesson.phase)
            c.is_wounded=yes
            training.teach(c)
            c.is_wounded=no
            training.remember_serving()
            c.command_queue_index=function()return serial+800 end
            training.teach(c)
            assert(earned[serial]==expected)
        end
    end
    active("derby","derby")
    training.teach(lord)
    assert(earned[lord.member]=="ulu_circuit_master")
    training.current=previous
    check("all Lord and Hero roles, same province, other owners, rehire and Derby exclusivity",serial==88)
end
r=setup()
roll=true
world[2].ruin,world[3].ruin=true,true
assert(register("crown"):is_valid()=="town1")
assert(register("stromfels"):is_valid()=="town1")
r.is_contained_in_region_group=no
assert(not register("crown"):is_valid() and not register("stromfels"):is_valid())
r.is_contained_in_region_group=yes
r.co,r.tz,turn=-1,9,9
assert(not register("crown"):is_valid())
turn=10
assert(register("crown"):is_valid()=="town1")
r.co,r.tz=0,9
assert(not register("crown"):is_valid())
r.tz=10
assert(register("crown"):is_valid())
r.is_province_capital=yes
assert(not register("crown"):is_valid())
r.is_province_capital=no
world[2].ruin,world[3].ruin=false,false
local count_before_crown=#cases
assert(register("crown"):is_valid())
check("Red Crown unlocks on turn 10, one 8% check for three eligible towns",#cases==count_before_crown+1 and cases[#cases]==8)
world[2].ruin,world[3].ruin=true,true
turn=21
r.owner.subculture=function()return "wh3_main_sc_ogr_ogre_kingdoms" end
assert(not register("crown"):is_valid() and not register("stromfels"):is_valid())
r.vamp=20
assert(not register("coach"):is_valid() and not register("scrap"):is_valid())
ogre=true
battle()
assert(register("coach"):is_valid() and register("scrap"):is_valid())
r.vamp=19
assert(not register("coach"):is_valid())
turn=turn+9
assert(register("scrap"):is_valid())
turn=turn+1
check("owner, map, corruption and recent Ogre battle gates", not register("scrap"):is_valid())
do
    r=setup()
    local scrap=register("scrap")
    turn,roll=7,true
    cm.pending_battle_cache_subculture_is_defender=yes
    battle()
    assert(not scrap:is_valid() and #cases==0)
    turn=8
    assert(scrap:is_valid()=="town1")
    -- Other settlements in the same province do not inherit the Ogre battle.
    assert(not scrap:is_valid({town1=true}))
    r.owner.subculture=function()return "wh3_main_sc_ksl_kislev" end
    values.ulu_batch_one.ogres.town2=turn
    assert(scrap:is_valid({town1=true})=="town2")
    assert(scrap:is_valid()=="town1")
    turn=17
    assert(scrap:is_valid()=="town2")
    turn=18
    check("scrap discovery from turn 8 rolls once per search in regions with a recent Ogre battle",
        not scrap:is_valid() and table.concat(cases,",")=="10,10,10,10")
end

for _,n in ipairs({10,20}) do
    r=place("loaf")
    delay=n
    r.co=24
    next_turn()
    assert(#dialogs==0)
    r.co=25
    next_turn()
    choose(1)
    assert(site(1).due==turn+n and r.level=="ulu_free_1")
    next_turn(n-1)
    assert(site(1).due==turn+1)
    next_turn()
    check("bakery delay "..n.." and no qualifying cult",not site(1) and not r.slot and #dialogs==1)
end
r=place("loaf")
r.co=25
next_turn()
choose(0)
check("free disband",not site(1) and gold==20000)

do
    local function exchange(n)
        local town=place("exchange")
        local issued={}
        cm.add_ancillary_to_faction=function(_,f,k)
            assert(f==town.owner and not issued[k], "Duplicate or misdirected standard")
            issued[k]=true
        end
        world[2].ruin=true
        cm.pending_battle_cache_faction_won_battle=no
        battle()
        assert(site(1).count==0 and #dialogs==0)
        cm.pending_battle_cache_faction_won_battle=yes
        for i=1,n do battle() end
        assert(site(1).count==n)
        if n<3 then assert(#dialogs==0) end
        world[2].ruin=false
        emit("RegionFactionChangeEvent",{region=function() return world[2] end})
        assert(#dialogs==(n==0 and 0 or 1))
        return town,issued
    end
    local town=exchange(0)
    check("no wagons when the last ruin is colonised",not site(1) and not town.slot and gold==20000)
    local standards={"ulu_last_stand","ulu_butchers_colours","ulu_marksman"}
    local total=0
    local function paths(n, order, left)
        local t,issued=exchange(n)
        local available="123"
        for i=1,#order do
            local digit=order:sub(i,i)
            local at=assert(available:find(digit))
            local s=site(1)
            assert(s.pending=="ulu_exchange_"..(n-i+1).."_"..available)
            choose(at-1) -- also fires the stale click again
            assert(issued[standards[tonumber(digit)]])
            available=available:sub(1,at-1)..available:sub(at+1)
            assert(s.count==n-i and s.standards==available)
            if i<n then
                local offers=#dialogs
                battle()
                assert(s.count==n-i and #dialogs==offers)
            end
        end
        if #order<n then choose(#available) end
        assert(gold==20000+1500*(n-#order) and not site(1) and not t.slot)
        assert(not t.bundles.ulu_kit and not t.bundles.ulu_wagons and not forces[1].bundles.ulu_salvage)
        for i,k in ipairs(standards) do assert((issued[k] or false)==(order:find(tostring(i))~=nil)) end
        total=total+1
        if #order<n then
            for i=1,#left do
                paths(n, order..left:sub(i,i), left:sub(1,i-1)..left:sub(i+1))
            end
        end
    end
    for n=1,3 do paths(n,"","123") end
    check("all 30 ordered banner and gold outcomes, including duplicate choices",total==30)

    -- Save after the reward is issued, before the callback opens the next menu.
    local _,interrupted=exchange(2)
    local callback=cm.callback
    cm.callback=noop
    choose(1)
    cm.callback=callback
    assert(interrupted.ulu_butchers_colours and site(1).count==1 and not site(1).pending)
    restore_sites()
    restore_sites()
    assert(#dialogs==2 and site(1).pending=="ulu_exchange_1_13")
    choose(2)
    check("interrupted trade restores only the remaining choices once",
        not site(1) and gold==21500 and not interrupted.ulu_marksman and not interrupted.ulu_last_stand)

    local t,issued=exchange(3)
    choose(1)
    local stale=site(1).pending
    next_turn()
    assert(site(1).pending==stale and stale=="ulu_exchange_2_13")
    t.owner={name=function() return "new_owner" end}
    emit("RegionFactionChangeEvent",{region=function()return t end})
    emit("DilemmaChoiceMadeEvent",{dilemma=function()return stale end,choice=function()return 0 end,
        faction=function()return world[2].owner end})
    check("transfer retires the Exchange and prevents a stale payment",
        not site(1) and issued.ulu_butchers_colours and not issued.ulu_last_stand and gold==20000)

    for i=0,1 do
        local _,old=exchange(2)
        site(1).pending="ulu_exchange_2"
        dialogs[1]=site(1).pending
        choose(i)
        if i==1 then
            assert(site(1).pending=="ulu_exchange_2_123")
            choose(2)
            assert(old.ulu_marksman)
            choose(2)
        end
        check("saved two-button Exchange offer "..i,not site(1) and gold==23000-i*1500)
    end
end
r=place("lanterns")
r.co=49
next_turn()
local defence="wh_main_effect_force_army_campaign_ambush_defence_success_chance"
assert(not forces[1].bundles.ulu_road[defence])
r.co=50
next_turn()
assert(forces[1].bundles.ulu_road[defence]==50)
r.co=-1
next_turn()
assert(site(1))
next_turn()
check("Lantern Road at 49, 50 and two turns of unrest",not site(1))
r=place("observatory")
r.tz=50
roll=true
next_turn() next_turn()
check("recurrent alignment and one application of the trait",#cases==2 and cases[1]==3 and r.bundles.ulu_alignment.duration==1
    and forces[1].bundles.ulu_winds.duration==5 and traits.wh3_main_trait_corrupted_tzeentch==20)
do
    r=place("observatory")
    local trait="wh3_main_trait_corrupted_tzeentch"
    -- Put a visitor, an immune Lord and a Lord from the neighbouring region
    -- through the same check. Both regions are in the same province.
    local function visitor(region, culture, points)
        local faction={culture=function() return culture end, at_war_with=yes}
        return setmetatable({
            region=function() return region end, faction=function() return faction end,
            has_trait=function() return points==20 end, trait_points=function() return points end,
        }, {__index=lord})
    end
    local enemy=visitor(r,"wh_main_brt_bretonnia",4)
    local immune=visitor(r,"wh3_main_tze_tzeentch",0)
    local trained=visitor(r,"wh_main_emp_empire",20)
    local away=visitor(world[2],"wh_main_emp_empire",0)
    r.characters_in_region=function() return list({lord,spy,enemy,immune,trained,away}) end
    local awards={}
    cm.force_add_trait=function(_,recipient,key,_,points)
        assert(key==trait and not awards[recipient])
        awards[recipient]=points
    end
    r.tz=50
    next_turn()
    check("a missed alignment at 50 gives Winds alone",#cases==1 and cases[1]==3 and not next(awards)
        and not r.bundles.ulu_alignment and forces[1].bundles.ulu_winds.duration==5)
    forces[1].bundles.ulu_winds=nil
    r.tz,roll=0,true
    next_turn()
    check("one alignment roll at zero affects susceptible local Lords on both sides",
        #cases==2 and cases[2]==3 and not forces[1].bundles.ulu_winds and #dialogs==0
        and r.bundles.ulu_alignment.wh3_main_effect_corruption_tzeentch_buildings_bad==100
        and r.bundles.ulu_alignment.duration==1 and awards[lord]==20 and awards[enemy]==16
        and not awards[spy] and not awards[immune] and not awards[trained] and not awards[away])
end
r=place("muster")
next_turn(4)
assert(#dialogs==0)
next_turn()
choose(0)
next_turn(11)
battle()
assert(r.level=="ulu_company_1" and gold==18000 and #dialogs==1)
r=place("muster")
r.vamp=30
battle()
choose(1)
check("pay once beyond T+10, or dismiss on defence",not site(1) and r.co==20 and r.vamp==10 and grants.ulu_quartermasters_ledger==1)
do
    local function behind()
        r=place("muster")
        gold=1999
        next_turn(5)
        assert(dialogs[1]=="ulu_muster_no0" and not site(1).arrears)
        choose(0)
        battle()
        assert(#dialogs==1 and site(1).arrears==1 and r.bundles.ulu_arrears.wh_main_effect_public_order_base==-5)
        restore_sites()
        next_turn()
        assert(dialogs[2]=="ulu_muster_late")
        choose(0)
        restore_sites()
        assert(site(1).arrears==2 and r.bundles.ulu_arrears.wh3_main_effect_corruption_vampiric_buildings_bad==10)
    end
    behind()
    gold=2000
    next_turn()
    assert(dialogs[3]=="ulu_muster")
    choose(0)
    restore_sites()
    next_turn(11)
    battle()
    check("two deferrals then pay exactly 2,000 once",gold==0 and #dialogs==3 and site(1).phase=="company"
        and not r.bundles.ulu_arrears and not grants.ulu_quartermasters_ledger)
    behind()
    next_turn()
    assert(dialogs[3]=="ulu_muster_last")
    cm:get_faction("wh_main_vmp_vampire_counts_qb1").is_dead=yes
    cm.find_valid_spawn_location_for_character_from_settlement=function()return -1,-1 end
    choose(0)
    assert(site(1).arrears==2)
    next_turn()
    r.co=100
    r.vamp=0
    choose(1)
    check("failed revolt leaves the dismissal and a single Ledger available at 100 Control",
        #dialogs==4 and not site(1) and gold==1999 and r.co==100 and grants.ulu_quartermasters_ledger==1
        and not r.bundles.ulu_arrears)
    behind()
    local requests,attacks=0,0
    local who="wh_main_vmp_vampire_counts_qb1"
    local host={name=function()return who end,is_dead=yes,is_null_interface=no,at_war_with=yes}
    local get=cm.get_faction
    function cm:get_faction(k) if k==who then return host end return get(self,k) end
    function cm:create_force_with_general(faction,units,key,x,y,_,subtype,_,_,_,_,_,fn)
        assert(faction==who and key=="town1" and subtype=="wh_main_vmp_master_necromancer")
        local _,n=units:gsub("wh_main_vmp_inf_grave_guard_0","")
        assert(n==3)
        requests=requests+1
        fn(77)
    end
    local commander={faction=function()return host end,has_military_force=yes,is_null_interface=no,
        military_force=function()return forces[1] end,is_besieging=no}
    function cm:get_character_by_cqi(i) assert(i==77) return commander end
    cm.enable_movement_for_character,cm.replenish_action_points=noop,noop
    function cm:attack_region(c,k) assert(c==commander and k=="town1") attacks=attacks+1 end
    next_turn()
    choose(0)
    restore_sites()
    check("third refusal creates a single attacking company without a dismissal reward",
        requests==1 and attacks==1 and not site(1) and not r.bundles.ulu_arrears and not grants.ulu_quartermasters_ledger)
    r=place("muster")
    local pb=cm.pending_battle
    function cm:pending_battle()
        local b=pb(self)
        b.has_contested_garrison,b.siege_battle,b.battle_type=no,no,function()return "land_normal" end
        return b
    end
    battle()
    assert(#dialogs==0)
    cm.pending_battle=pb
    battle()
    restore_sites()
    choose(0)
    local function arrived()
        emit("CharacterFinishedMovingEvent",{character=function()return lord end})
        return forces[1].bundles.ulu_company_winds
    end
    assert(not arrived())
    local original=r.owner.subculture
    r.owner.subculture=function()return "wh_main_sc_vmp_vampire_counts" end
    assert(arrived().wh3_main_effect_winds_of_magic_pool_cap==10)
    lord.region=function()return world[2] end
    assert(arrived())
    world[2].province_name=function()return "elsewhere" end
    assert(not arrived())
    r.owner.subculture=original
    check("field victories do not trigger Pay Parade and reserve capacity follows Vampire Counts across the province boundary",
        #dialogs==1 and gold==18000)
    for _,reason in ipairs({"demolition","capture","razing"}) do
        behind()
        gold=2000
        next_turn()
        restore_sites()
        assert(site(1).pending=="ulu_muster" and site(1).arrears==2)
        if reason=="demolition" then
            cm:remove_faction_foreign_slots_from_region(8,1)
        else
            if reason=="capture" then r.owner={name=function()return "other" end}
            else r.ruin=true end
            emit("RegionFactionChangeEvent",{region=function()return r end})
        end
        choose(1)
        choose(0)
        restore_sites()
        check(reason.." during Pay Parade clears arrears without paying or granting a Ledger",
            not site(1) and not r.bundles.ulu_arrears and gold==2000 and r.co==-5 and not next(grants))
    end
    r=place("muster")
    gold=0
    next_turn(4)
    restore_sites()
    assert(#dialogs==0)
    next_turn()
    battle()
    restore_sites()
    assert(#dialogs==1 and site(1).pending=="ulu_muster_no0")
    choose(1)
    restore_sites()
    check("a fifth-turn defence offers one Pay Parade and dismissal still works at zero gold",
        gold==0 and grants.ulu_quartermasters_ledger==1 and not site(1) and r.co==20)
    -- Older saves stored a retry date but no refusal counter. They must
    -- resume on that date without inventing arrears for untracked choices.
    r=place("muster")
    gold=1999
    site(1).request,site(1).retry="muster",turn+1
    restore_sites()
    battle()
    assert(#dialogs==0 and not r.bundles.ulu_arrears)
    next_turn()
    assert(dialogs[1]=="ulu_muster_no0" and not site(1).arrears)
    choose(0)
    check("a pre-update deferral resumes with no inherited penalties",
        site(1).arrears==1 and not r.bundles.ulu_arrears.wh3_main_effect_corruption_vampiric_buildings_bad)
    r=place("muster")
    r.level,site(1).phase="ulu_company_1","company"
    restore_sites()
    next_turn(15)
    battle()
    check("a pre-update company stays paid after loading and another defence",
        site(1).phase=="company" and gold==20000 and #dialogs==0 and not next(grants))
end
r=place("stromfels")
function lord:command_queue_index() return 77 end
function cm:trigger_incident_with_targets(fac,key,f1,f2,recipient,force,region,settlement)
    assert(key=="ulu_stromfels" and fac==1 and recipient==77 and not site(1))
    assert(f1==0 and f2==0 and force==0 and region==0 and settlement==0)
    grants.blessing=(grants.blessing or 0)+1
end
traits.wh2_main_trait_wins_at_sea=3
lord.hero=true
next_turn()
assert(site(1) and not grants.blessing)
lord.hero=false
next_turn()
restore_sites()
next_turn()
check("shrine waits then tops up both traits and names the recipient once",not site(1) and grants.blessing==1
    and traits.wh2_main_trait_sea_legs==8 and traits.wh2_main_trait_wins_at_sea==9)
do
    r=place("stromfels")
    local legs,wins="wh2_main_trait_sea_legs","wh2_main_trait_wins_at_sea"
    traits[legs],traits[wins]=8,9
    function cm:random_number() error("no eligible Lord") end
    next_turn()
    assert(site(1))
    -- A fully trained Lord and a Hero must both be left out of the draw.
    local veteran=setmetatable({trait_level=function(_,k) return k==legs and 1 or 3 end},{__index=lord})
    local other=setmetatable({trait_level=function() return 0 end},{__index=lord})
    function r.owner:character_list() return list({veteran,other,spy,lord}) end
    function cm:random_number(n) assert(n==2) return 2 end
    function lord:command_queue_index() return 81 end
    function cm:force_add_trait(c,k,notify,n)
        assert(c==lord and k==wins and notify and n==6)
        traits[k]=traits[k]+n
    end
    function cm:trigger_incident_with_targets(_,key,_,_,recipient)
        assert(key=="ulu_stromfels" and recipient==81)
        grants.blessing=(grants.blessing or 0)+1
    end
    traits[wins]=3
    next_turn()
    check("shrine skips fully trained Lords and tops up only the chosen Lord's unfinished trait",
        not site(1) and grants.blessing==1 and traits[legs]==8 and traits[wins]==9)
end
r=place("scrap")
next_turn()
battle() battle() battle()
next_turn()
roll=true
next_turn()
battle() battle() battle()
next_turn()
check("scrap chance 2, 5, 5 then stops",table.concat(cases,",")=="2,5,5" and r.level=="ulu_launcher_1")
do
    r=place("scrap")
    local pending,at,completed=cm.pending_battle,world[2],0
    function cm:pending_battle()
        local pb=pending(self)
        pb.region_data=function()return {region=function()return at end} end
        return pb
    end
    cm.pending_battle_cache_faction_won_battle=no
    cm.pending_battle_cache_faction_is_defender=no
    function cm:trigger_incident_with_targets(_,id)
        assert(id=="ulu_launcher" and r.level=="ulu_launcher_1")
        completed=completed+1
    end
    world[2].province_name=function()return "elsewhere" end
    battle()
    assert(site(1).count==2)
    at=world[3]
    battle() battle() battle()
    restore_sites()
    assert(site(1).count==5 and r.bundles.ulu_chance.ulu_progress_chance==5)
    for _=1,97 do battle() end
    next_turn(0)
    assert(site(1).count==100 and #cases==0 and completed==0 and r.level=="ulu_scrap_1")
    roll=true
    next_turn()
    restore_sites()
    battle()
    next_turn()
    check("Scrapheap counts third-party battles province-wide and completes once after reloading",
        completed==1 and table.concat(cases,",")=="100" and not r.bundles.ulu_chance
        and r.level=="ulu_launcher_1" and r.hp==100)
end
for i=0,1 do
    r=place("coach")
    local purges=0
    for index,town in ipairs(world) do town.vamp=45*index-35 town.tz=12 end
    function cm:change_corruption_in_province_by(province,kind,amount,reason)
        assert(province=="province" and kind=="wh3_main_corruption_vampiric" and amount==-100 and reason=="events")
        purges=purges+1
        for _,town in ipairs(world)do town.vamp=math.max(0,town.vamp+amount)end
    end
    restore_sites()
    assert(site(1).count==0 and not site(1).pending)
    battle() battle()
    restore_sites()
    assert(site(1).count==2)
    next_turn(50)
    assert(#dialogs==0)
    battle()
    assert(site(1).pending=="ulu_coach" and #dialogs==1)
    battle()
    assert(site(1).count==3 and #dialogs==1)
    choose(i)
    restore_sites()
    battle()
    next_turn()
    assert(#dialogs==1)
    if i==0 then
        check("three unique Coach Heroes, no repeat",grants.wh_main_vmp_vampire_death==1 and grants.wh_main_vmp_wight_king==1 and grants.wh_main_vmp_banshee==1)
        assert(purges==0 and #r.owner.pool==0 and site(1).phase=="retinue")
    else
        check("burnt Coach gives no mobile Heroes",not next(grants) and r.level=="ulu_remains_1")
        assert(purges==1 and #r.owner.pool==1 and r.owner.pool[1].n==1)
        assert(r.owner.pool[1].unit_record():key()=="ulu_emp_inf_keepers_of_the_pyre")
        for _,town in ipairs(world) do assert(town.tz==12 and town.vamp==0) end
        r.vamp=34
        restore_sites()
        next_turn()
        assert(r.vamp==34 and purges==1 and #r.owner.pool==1)
        check("the purge and Regiment of Renown are issued once",values.ulu_batch_one.rights.test.coach.done)
    end
end
do
    r=place("coach")
    battle() battle()
    emit("FactionTurnEnd",{faction=function()return r.owner end})
    -- The engine can already return is_factions_turn() while it still
    -- reports the previous turn number, before WorldStartRound.
    battle()
    check("a third battle between turns records the request without opening it",
        site(1).count==3 and site(1).request=="coach" and not site(1).pending and #dialogs==0)
    next_turn()
    assert(site(1).pending=="ulu_coach" and #dialogs==1)
    choose(1)
    next_turn()
    assert(site(1).phase=="remains" and #dialogs==1 and #r.owner.pool==1)
end
do
    for _,kind in ipairs({"absent","embedded","neighbour"}) do
        r=place("crown")
        if kind=="absent" then r.owner.character_list=function()return list({lord})end
        elseif kind=="embedded" then spy.is_embedded_in_military_force=yes
        else spy.region=function()return world[2]end end
        emit("FactionTurnEnd",{faction=function()return r.owner end})
        next_turn()
        check("Red Crown rolls once with Hero "..kind, #dialogs==0 and #cases==1 and cases[1]==2 and not site(1).request)
    end
end
r=place("crown")
roll=true
emit("FactionTurnEnd",{faction=function()return r.owner end})
next_turn()
assert(#cases==0 and dialogs[1]=="ulu_investigate")
choose(0)
check("investigation priority and one discounted charge",not site(1) and gold==18000)
do
    for _,spent in ipairs({false,true}) do
        r=place("crown")
        site(1).spent=spent
        gold=1999
        emit("FactionTurnEnd",{faction=function()return r.owner end})
        next_turn()
        assert(dialogs[1]=="ulu_investigate_no0" and #cases==0)
        choose(1)
        assert(not site(1) and site(2).spent==spent and gold==1999)
        next_turn()
        check("moving the Red Crown preserves its event state, spent "..tostring(spent),#cases==(spent and 0 or 1))
    end
    r=place("crown")
    world[2].ruin,world[3].ruin=true,true
    gold=1999
    emit("FactionTurnEnd",{faction=function()return r.owner end})
    next_turn()
    assert(#dialogs==0 and not site(1).request and gold==1999)
    gold=2000
    emit("FactionTurnEnd",{faction=function()return r.owner end})
    next_turn()
    assert(dialogs[1]=="ulu_investigate_no1")
    choose(0)
    check("no destination, two blocked choices and exact payment on retry",not site(1) and gold==0 and #cases==0)
end
r=place("crown")
roll=true
next_turn()
world[2].block=true
choose(0)
assert(site(1) and not site(2) and r.hp==100 and not site(1).spent)
world[2].block=false
next_turn()
choose(0)
assert(site(1).spent and site(2) and r.hp==50)
roll=false
next_turn()
check("failed spread preserves camp, successful spread leaves a single new roll",#cases==2 and site(2).last==turn)
r=place("crown")
world[2].ruin,world[3].ruin=true,true
roll=true
next_turn()
check("no destination still offers the fight",dialogs[1]=="ulu_rise_no0")

-- A destination can be lost while the player is reading the dilemma.
r=place("crown")
roll=true
next_turn()
world[2].ruin=true
choose(0)
check("a lost destination cannot consume or damage the source",site(1) and r.hp==100 and not site(2))
r=place("coach")
battle() battle() battle()
r.owner={name=function()return "other" end}
emit("RegionFactionChangeEvent",{region=function()return r end})
choose(0)
check("capture cancels a pending Coach reward",not site(1) and not next(grants))

r=place("loaf")
r.co=25
next_turn()
choose(1)
r.ruin=true
emit("RegionFactionChangeEvent",{region=function()return r end})
next_turn(20)
check("razing cancels the bakery timer",not site(1) and #dialogs==1)

r=place("crown")
local by_lord=forces[1].bundles
assert(by_lord.ulu_camp.wh2_dlc16_effect_stealth_bonus==1)
emit("CharacterFinishedMovingEvent",{character=function()return lord end})
assert(by_lord.ulu_camp.wh_main_effect_force_army_campaign_ambush_attack_success_chance==10)
world[2].province_name=function()return "elsewhere" end
lord.region=function()return world[2] end
emit("CharacterFinishedMovingEvent",{character=function()return lord end})
check("the camp bonus falls off on crossing a province boundary",not by_lord.ulu_camp)

r=place("lanterns")
local foe={name=function()return "foe" end,at_war_with=yes}
lord.faction=function()return foe end
emit("CharacterFinishedMovingEvent",{character=function()return lord end})
choose(1)
local light=forces[1].bundles.ulu_light
assert(light.duration==5 and light.wh2_dlc16_effect_stealth_bonus==-5 and
    light.wh_main_effect_force_army_campaign_ambush_attack_success_chance==-30)
next_turn(4)
assert(forces[1].bundles.ulu_light)
next_turn()
check("five turns of light and no second lighting choice",not forces[1].bundles.ulu_light and #dialogs==1)

r=place("beacon")
assert(site(1).sea=="river")
function cm:set_unit_hp_to_unary_of_maximum(u,p) u.hp=p*100 end
for _,name in ipairs({"test","ally","enemy","neutral"}) do
    local unit={hp=100,uses_hitpoints_in_campaign=yes,percentage_proportion_of_full_strength=function(self)return self.hp end}
    local water="river"
    local docked=false
    local captain={is_at_sea=yes,has_sea_region=yes,in_port=function()return docked end,
        region_data=function()return {key=function()return water end} end}
    local fleet={has_general=yes,general_character=function()return captain end, unit_list=function()return list({unit}) end}
    local faction={name=function()return name end,is_human=no,military_force_list=function()return list({fleet}) end}
    local context={faction=function()return faction end}
    emit("FactionTurnStart",context)
    emit("FactionTurnStart",context)
    assert(unit.hp==92)
    turn=turn+1
    docked=true
    emit("FactionTurnStart",context)
    turn=turn+1
    docked,water=false,"gulf"
    emit("FactionTurnStart",context)
    assert(unit.hp==92)
end
check("all allegiances at sea, docked exemption and crossing the sea boundary",true)

-- New placements. Give one player one vacancy, so we can count every roll.
do
    local town = setup()
    world[2].ruin,world[3].ruin,roll = true,true,true
    local f, data = town.owner,values.ulu_batch_one
    local race, area, climate, tier, trade, nearby, lord_here, capital, corruption =
        "wh_main_sc_emp_empire", "", "plain", 2, false, false, false, true, 19
    function f:subculture() return race end
    function town:is_province_capital() return capital end
    function town:is_contained_in_region_group(k) return k=="cai_region_hint_area_"..area end
    function town:province_name() return "wh3_main_combi_province_peak_pass" end
    function town:characters_in_region() return list(lord_here and {lord} or {}) end
    function town:adjacent_region_list() return list(nearby and {world[2]} or {}) end
    world[2].settlement=function() return {get_climate=function()return "climate_magicforest" end} end
    function town:settlement()
        return {get_climate=function()return climate end, is_port=function()return climate=="port" end,
            primary_slot=function()return {has_building=yes,building=function()return {
                building_level=function()return tier end} end} end}
    end
    function cm:get_corruption_value_in_region()return corruption end
    function cm:faction_list()return list({{is_dead=no,subculture=function()return "wh_main_sc_dwf_dwarfs" end}}) end
    function f:trade_agreement_with()return trade end
    local function valid(kind, ok)
        cases={}
        local c=register(kind)
        turn=c.valid_from_turn-1
        assert(not c:is_valid() and #cases==0)
        turn=turn+1
        local key=c:is_valid()
        assert((key=="town1")==ok and #cases==(ok and 1 or 0),kind)
        if ok then
            assert(cases[1]==c.chance_if_valid and not c:is_valid({town1=true}) and #cases==1)
        end
    end
    valid("pits",false)
    corruption=20 valid("pits",true)
    corruption,race=0,"wh2_main_sc_skv_skaven" valid("pits",true)
    local pits=register("pits")
    world[2].ruin,world[3].ruin,cases=false,false,{}
    assert(pits.chance_if_valid==5 and pits.valid_from_turn==15 and pits:is_valid())
    check("All eligible Pits share one 5% roll on turn 15", #cases==1 and cases[1]==5)
    world[2].ruin,world[3].ruin=true,true
    valid("garden",false)
    race="wh_main_sc_emp_empire"
    valid("caps",false)
    climate="climate_mountain" valid("caps",true)
    area,climate="badlands","plain" valid("caps",true)
    valid("roost",false)
    data.visits={town1=0} valid("roost",false)
    data.visits.town1=1 valid("roost",true)
    area,capital="cathay",false valid("roost",false)
    capital=true valid("roost",true)
    local roost=register("roost")
    world[2].ruin,world[3].ruin,cases=false,false,{}
    world[2].is_province_capital,world[3].is_province_capital=yes,yes
    world[2].is_contained_in_region_group,world[3].is_contained_in_region_group=yes,yes
    assert(not roost.valid_subcultures and roost.valid_from_turn==10 and roost:is_valid())
    check("Roost shares one 8% discovery roll across eligible capitals on turn 10",#cases==1 and cases[1]==8)
    world[2].ruin,world[3].ruin=true,true
    valid("garden",false)
    area="empire" valid("garden",true)
    do
        local garden, original = register("garden"), town.province_name
        assert(garden.valid_from_turn==5 and garden.chance_if_valid==5)
        capital=false
        for _,sc in ipairs({"wh_main_sc_emp_empire","wh_main_sc_brt_bretonnia",
                            "wh3_main_sc_ksl_kislev","wh_main_sc_vmp_vampire_counts"}) do
            race=sc
            for _,zone in ipairs({"empire","bretonnia","kislev"}) do
                area=zone
                valid("garden",true)
            end
        end
        area=""
        for _,province in ipairs({"the_wasteland","northern_sylvania","southern_sylvania"}) do
            function town:province_name() return "wh3_main_combi_province_"..province end
            valid("garden",true)
        end
        race="wh2_dlc11_sc_cst_vampire_coast"
        valid("garden",false)
        town.province_name, race, area, capital = original, "wh_main_sc_emp_empire", "empire", true
        world[2].ruin,world[3].ruin,cases=false,false,{}
        check("Garden shares one 5% roll from turn 5 across eligible settlements",
            garden:is_valid() and #cases==1 and cases[1]==5)
        world[2].ruin,world[3].ruin=true,true
    end
    area="southlands" valid("sotek",false)
    local key="test/"..town:province_name()
    data.skaven={[key]=0} valid("sotek",false)
    data.skaven[key]=1
    do
        local pit=register("sotek")
        assert(pit.valid_from_turn==10 and pit.chance_if_valid==10)
        for _,sc in ipairs({"wh2_main_sc_lzd_lizardmen","wh2_main_sc_hef_high_elves",
                            "wh_main_sc_brt_bretonnia","wh_main_sc_emp_empire"}) do
            race=sc
            area="southlands" valid("sotek",true)
            area="lustria" valid("sotek",true)
        end
        race="wh2_main_sc_skv_skaven" valid("sotek",false)
        race="wh_main_sc_emp_empire"
        data.skaven={["other/"..town:province_name()]=turn} valid("sotek",false)
        data.skaven={[key]=turn}
        valid("sotek",true)
        data.skaven["test/"..world[2]:province_name()]=turn
        world[2].ruin,world[3].ruin,cases=false,false,{}
        check("Pit of Sotek shares one 10% roll from turn 10 across qualifying settlements",
            pit:is_valid() and #cases==1 and cases[1]==10)
        world[2].ruin,world[3].ruin=true,true
    end
    area="empire" valid("sotek",false)
    do
        local workshop=register("workshop")
        assert(workshop.valid_from_turn==15 and workshop.chance_if_valid==5)
        trade=true valid("workshop",false)
        tier=3
        for _,sc in ipairs({"wh_main_sc_emp_empire","wh_main_sc_brt_bretonnia",
                            "wh3_main_sc_ksl_kislev","wh3_main_sc_cth_cathay"}) do
            race,trade=sc,false valid("workshop",false)
            trade=true valid("workshop",true)
        end
        race="wh2_main_sc_skv_skaven" valid("workshop",false)
        race,trade="wh_main_sc_dwf_dwarfs",false valid("workshop",true)
        local other=world[2]
        local original=other.settlement
        other.settlement,other.ruin,cases=town.settlement,false,{}
        check("tier 3 Workshops share one 5% roll from turn 15 and Dwarfs need no trade agreement",
            workshop:is_valid() and #cases==1 and cases[1]==5)
        other.settlement,other.ruin=original,true
    end
    valid("manann",false)
    race="wh_main_sc_emp_empire"
    valid("akshina",false)
    nearby=true valid("akshina",true)
    nearby,area=false,"kislev" valid("akshina",true)
    do
        local house,other=register("akshina"),world[2]
        assert(house.valid_from_turn==10 and house.chance_if_valid==8 and not house.valid_subcultures)
        local old_capital=other.is_province_capital
        other.is_province_capital,other.ruin,cases=yes,false,{}
        assert(house:is_valid()=="town1" and #cases==1 and cases[1]==8)
        assert(house:is_valid({town1=true})=="town2" and #cases==2)
        other.slot=true
        check("Safe House checks both capitals together from turn ten and skips occupied slots",
              not house:is_valid({town1=true}) and #cases==2)
        other.is_province_capital,other.ruin,other.slot=old_capital,true,nil
    end
    capital=false valid("akshina",false)
    valid("manann",false)
    climate="port"
    do
        local temple=register("manann")
        assert(temple.valid_from_turn==5 and temple.chance_if_valid==5)
        for _,sc in ipairs({"wh_main_sc_emp_empire","wh_main_sc_brt_bretonnia","wh3_main_sc_ksl_kislev","wh2_main_sc_hef_high_elves"}) do
            race=sc valid("manann",true)
        end
        race="wh2_main_sc_skv_skaven" valid("manann",false)
        race="wh_main_sc_emp_empire"
        local before,original=turn,world[2].settlement
        world[2].settlement,world[2].ruin,turn,cases=town.settlement,false,4,{}
        assert(not temple:is_valid() and #cases==0)
        turn=5
        assert(temple:is_valid()=="town1" and #cases==1 and cases[1]==5)
        assert(temple:is_valid({town1=true})=="town2" and #cases==2)
        check("Manann makes one shared 5% roll from turn five across eligible ports",
              not temple:is_valid({town1=true,town2=true}) and #cases==2)
        world[2].settlement,world[2].ruin,turn=original,true,before
    end
    valid("dragon",false)
    lord_here=true valid("dragon",true)
    do
        local challenge=register("dragon")
        local saved,province=turn,town.province_name
        assert(challenge.valid_from_turn==15 and challenge.chance_if_valid==5)
        turn,cases=14,{}
        assert(not challenge:is_valid() and #cases==0)
        turn=15
        local people=town.characters_in_region
        town.characters_in_region=function()return list({{hero=true,faction=function()return f end}}) end
        assert(not challenge:is_valid() and #cases==0)
        town.characters_in_region=people
        town.province_name=function()return "inland" end
        assert(not challenge:is_valid())
        town.province_name=province
        local old_province,old_people=world[2].province_name,world[2].characters_in_region
        world[2].ruin=false
        world[2].province_name,world[2].characters_in_region=province,town.characters_in_region
        assert(not challenge:is_valid({town1=true,town2=true}) and #cases==0)
        assert(challenge:is_valid()=="town1" and #cases==1 and cases[1]==5)
        check("Blood Dragon makes one shared roll for eligible regions from turn 15",
              challenge:is_valid({town1=true})=="town2" and #cases==2)
        world[2].province_name,world[2].characters_in_region=old_province,old_people
        world[2].ruin,turn=true,saved
    end
    valid("dancers",false)
    nearby=true valid("dancers",true)
    nearby,climate=false,"climate_magicforest" valid("dancers",true)
    check("ten selectors, first turns, one roll per type, races and nine versus ten turns", true)
end

local function owner_event(name) emit(name,{faction=function()return world[1].owner end}) end
local function troops(artillery)
    local unit={has_force_commander=yes, force_commander=function()return lord end,faction=lord.faction,
        is_unit_in_set=function(_,k)return artillery and k=="all_land_artillery" end}
    for i=1,2 do emit("UnitTrained",{unit=function() return unit end}) end
end
local function pit(r)
    r.pool={}
    function r.owner:mercenary_pool()return {mercenary_pool_units=function()return list(r.pool) end} end
    function r.owner:is_dead()return false end
    function cm:set_mercenary_pool_unit_scripted_capacity_bonus(a,n,k)
        assert(k=="ulu_pits")
        a.limit=n
    end
    function cm:add_unit_to_faction_mercenary_pool(f,k,group,n,_,cap,rate)
        assert(f==r.owner and group=="wh_dlc04_emp_units_of_renown_pool" and n==1 and cap==1 and rate==.1)
        local entry={stock=n,key=k}
        function entry:unit_record()return {key=function()return k end} end
        table.insert(r.pool,entry)
    end
    function cm:add_units_to_faction_mercenary_pool()error("Pits should never refill the pool on a reload")end
    function cm:apply_custom_effect_bundle_to_faction(b,f)
        assert(b.key=="ulu_grafts" and f==r.owner)
        r.grafts=b
    end
    function cm:get_corruption_value_in_region()return r.rats end
end
do
    local town = place("pits",pit)
    local hp=100
    local unit={command_queue_index=function()return 45 end,uses_hitpoints_in_campaign=no,
        percentage_proportion_of_full_strength=function()return hp end}
    forces[1].unit_list=function()return list({unit}) end
    function cm:set_unit_hp_to_unary_of_maximum(_,v)hp=math.floor(120*v+0.5)*100/120 end
    local function damage(n,after,start)
        hp,town.rats=start or 100,n
        owner_event("FactionTurnEnd")
        hp=after or hp
        emit("EndOfRound")
        emit("EndOfRound")
        return hp
    end
    assert(#town.pool==1 and town.pool[1].key=="ulu_skv_mon_locksmith" and town.pool[1].stock==1)
    assert(town.grafts.ulu_grafts==-30 and town.grafts.ulu_lock_rank==9 and town.grafts.duration==0)
    town.pool[1].stock=0
    restore_sites()
    check("Pits restore neither duplicates nor refreshes the Locksmith",
          #town.pool==1 and town.pool[1].stock==0 and site(1).locksmith)
    assert(damage(99)==100 and damage(100)<=98 and damage(100,82)==82 and damage(99)==100)
    assert(damage(100,nil,100/120)==100/120)
    unit.uses_hitpoints_in_campaign=yes
    function cm:set_unit_hp_to_unary_of_maximum(_,v)hp=v*100 end
    assert(damage(100,nil,1/121)==1/121)
    assert(damage(100,99)==98)
    lord.in_settlement=yes
    assert(damage(100)==100)
    lord.in_settlement,lord.is_at_sea=no,yes
    assert(damage(100)==100)
    lord.is_at_sea=no
    function lord:region()return {province_name=function()return "outside" end} end
    assert(damage(100)==100)
    town.ruin=true emit("RegionFactionChangeEvent",{region=function()return town end})
    check("Pits floor rounds to whole models, preserves higher losses and spares garrisons", not site(1) and town.pool[1].limit==-1)
    assert(town.grafts.ulu_grafts==-30)
end
-- An older save can have unused stock, fielded units or a replacement
-- timer. Only the scripted bonus owned by the Pits may be retired.
for _,case in ipairs({
    {"unused",true,1,0}, {"fielded",true,0,1}, {"cooling",true,0,0,6},
    {"Skaven unused",false,2,0}, {"Skaven fielded",false,0,2}, {"Skaven cooling",false,0,1,5}
}) do
    local scenario,foreign,stock,count,cooldown=unpack(case)
    local town=place("pits",pit)
    site(1).locksmith,site(1).foreign=nil,foreign
    town.pool[1]=nil
    local legacy="wh2_dlc16_skv_mon_hell_pit_abomination_ror_0"
    cm:add_unit_to_faction_mercenary_pool(town.owner,legacy,"wh_dlc04_emp_units_of_renown_pool",1,100,1,.1)
    local old,field=town.pool[1],{}
    old.stock,old.cooldown,old.limit,old.other=stock,cooldown,foreign and 0 or 1,2
    for n=1,count do field[n]={unit_key=function()return legacy end,command_queue_index=function()return 200+n end} end
    forces[1].unit_list=function()return list(field)end
    function cm:remove_unit_from_character() error("Touched fielded unit during migration") end
    function cm:grant_unit_to_character() error("Granted a free regiment") end
    restore_sites()
    restore_sites()
    local new=town.pool[2]
    assert(#town.pool==2 and new.key=="ulu_skv_mon_locksmith" and new.stock==1)
    assert(old.limit==(foreign and -1 or 0) and site(1).locksmith)
    assert(#field==count and old.stock==stock and old.cooldown==cooldown and old.other==2)
    new.stock=0
    town.ruin=true emit("RegionFactionChangeEvent",{region=function()return town end})
    restore_sites()
    check("Pits preserve existing units and stock on migration, "..scenario,
          not site(1) and old.limit==(foreign and -1 or 0) and new.limit==-1 and new.stock==0)
end

r=place("caps")
r.surplus=3 next_turn()
lord.is_caster=yes
emit("CharacterRecruited",{character=function()return lord end})
assert(not traits.ulu_mad_cap_taste)
assert(#dialogs==0 and forces[1].bundles.ulu_madcaps.wh3_main_effect_winds_of_magic_pool_cap==20)
r.surplus=4 next_turn()
choose(0)
for i=1,2 do emit("CharacterRecruited",{character=function()return lord end}) end
check("growers double the army effects and train new casters once",site(1).phase=="growers" and #dialogs==1
    and forces[1].bundles.ulu_madcaps.wh_main_effect_character_stat_miscast==40 and traits.ulu_mad_cap_taste==1 and r.surplus==4)
next_turn()
assert(#dialogs==1 and not site(1).pending and not site(1).request)
cm:remove_faction_foreign_slots_from_region(8,1)
check("demolition ends the provincial Mad Cap effects but the trained caster retains the trait",
    not site(1) and not forces[1].bundles.ulu_madcaps and traits.ulu_mad_cap_taste==1)
r=place("caps",function(a)a.surplus=4 end)
assert(#dialogs==1 and site(1).pending=="ulu_caps")
choose(1)
next_turn()
lord.is_caster=yes
emit("CharacterRecruited",{character=function()return lord end})
check("four surplus on discovery, no choice or trait after the Squigs take over",
    #dialogs==1 and not site(1).pending and not site(1).request and r.surplus==4 and not traits.ulu_mad_cap_taste)
r=place("caps",function(a)a.surplus=5 end)
choose(1)
check("surplus on discovery, Squigs remove both magic effects",site(1).phase=="squigs" and r.surplus==5 and not forces[1].bundles.ulu_madcaps)

local function roost_targets()
    local enemy={command_queue_index=function()return 51 end}
    function r.owner:at_war_with(other)return other==enemy end
    local heroes={}
    for i=1,10 do
        heroes[i]={hero=true, is_wounded=no, faction=function()return enemy end,
            command_queue_index=function()return i+10 end,
            character_details=function()return {is_immortal=function()return i==9 end} end}
    end
    local number=0
    world[3].characters_in_region=function()
        local people={spy, {hero=true, faction=function()return enemy end, is_wounded=yes},
            {hero=true, faction=function()return {} end,is_wounded=no}}
        for i=1,number do people[#people+1]=heroes[i] end
        if number>0 then people[#people+1]=heroes[1] end
        return list(people)
    end
    return function(n)number=n end, heroes
end
do
    r=place("roost")
    local count, heroes=roost_targets()
    local s, original, changes=site(1), cm.foreign_slot_instantly_dismantle_building, 0
    function cm:foreign_slot_instantly_dismantle_building(slot)
        changes=changes+1
        original(self,slot)
    end
    restore_sites()
    assert(s.crowmen and changes==0)
    s.crowmen=nil
    restore_sites()
    restore_sites()
    check("old Roost recounts once, preserving start turn, slot and site",changes==1 and s.crowmen and s==site(1)
        and s.started==turn and r.level=="ulu_roost_1" and MINOR_CULT_REGIONS.town1=="mc_ulu_roost")
    count(1) next_turn(0)
    count(0) next_turn()
    assert(#cases==0 and r.bundles.ulu_crowmen.wh_main_effect_agent_action_success_chance_enemy_building==-40)
    count(4)
    function r.owner:region_list()return list({r,world[2]}) end
    next_turn()
    assert(#cases==0)
    function r.owner:region_list()return list(world) end
    for i=1,10 do count(i) next_turn() end
    check("one roll per turn, distinct unwounded enemies in owned territory, including distant regions",
        table.concat(cases,",")=="3,4,5,6,7,8,9,10,10,10" and not s.pending)
    local labels=dofile("labels.lua")
    local old_common, old_cco=common,cco
    local reports, picked, removed, snapshot={},10,false
    common={get_localised_string=function(k)return labels[k]end, set_context_value=function(key,report)
        assert(key==(picked==10 and "ulu_feather_51" or "ulu_feather_wounded_51") and not removed)
        snapshot=report
    end}
    function cco(kind,id)
        assert((kind=="CcoCampaignCharacter" and id==picked+10) or (kind=="CcoCampaignSettlement" and id==73))
        return {Call=function(_,k)
            assert(not removed)
            return k=="CharacterTypeName" and "Bright Wizard" or (id==73 and "Helmgart" or "Johann")
        end}
    end
    world[3].settlement=function()return {cqi=function()return 73 end}end
    function cm:random_number(n)assert(n==10) return picked end
    function cm:kill_character(id)assert(id==20 and not removed) removed=true end
    function cm:wound_character(hero,n)assert(hero==heroes[9] and n==5 and not removed) removed=true end
    function cm:trigger_incident_with_targets(fac,key,enemy,_,_,_,where)
        assert(fac==1 and key==(picked==10 and "ulu_feather" or "ulu_feather_wounded")
            and enemy==51 and where==3 and removed)
        reports[#reports+1]=snapshot
    end
    roll=true next_turn()
    picked,removed=9,false
    next_turn()
    local restored={}
    common.set_context_value=function(key,text)restored[key]=text end
    restore_sites()
    check("both event reports survive reloading after their Heroes leave the map",
        restored.ulu_feather_51==reports[1] and restored.ulu_feather_wounded_51==reports[2])
    common,cco=old_common,old_cco
    check("all targets remain eligible above the cap, one named result each turn, no cooldown",
        #reports==2 and reports[1]:find("killed Johann (Bright Wizard) in Helmgart",1,true)
        and reports[2]:find("wounded Johann (Bright Wizard) in Helmgart for 5 turns",1,true))
    emit("CharacterSackedSettlement",{garrison_residence=function()return lord end})
    next_turn()
    check("sack removes Roost, penalty and rolls",not site(1) and not r.bundles.ulu_crowmen and #cases==12)
end

r=place("garden",function(a)function a.owner:subculture()return "wh_main_sc_vmp_vampire_counts" end end)
local corpses=0
function cm:get_or_create_faction_province_persistent_pooled_resource_manager()
    return {resource=function(_,k)assert(k=="wh3_dlc29_vmp_corpses")return 42 end}
end
function cm:pooled_resource_factor_transaction(a,key,n)assert(a==42 and key=="vmp_provincial_actions") corpses=corpses+n end
next_turn() next_turn()
check("the Counts use their own Garden and receive one corpse transaction per turn",site(1).phase=="crypt" and corpses==200)
r=place("garden")
next_turn()
check("living Garden stays sealed",site(1).phase=="garden" and not forces[1].bundles.ulu_morr)
do
    local button = {off=false, text="Raise the Dead"}
    function button:IsDisabled() return self.off end
    function button:GetTooltipText() return self.text end
    function button:SetDisabled(v) self.off=v end
    function button:SetTooltipText(v) self.text=v end
    local location, sc = r, "wh_main_sc_vmp_vampire_counts"
    function lord:faction() return {name=function()return "visitor" end,is_factions_turn=yes,subculture=function()return sc end} end
    function lord:command_queue_index() return 42 end
    function lord:region() return location end
    function cm:get_local_faction_name() return "visitor" end
    function cm:get_character_by_cqi(n) assert(n==42) return lord end
    core.get_ui_root=noop
    function find_uicomponent(_,_,_,key)
        assert(key=="button_mercenary_recruit_"..(sc=="wh_main_sc_vmp_vampire_counts"
            and "wh3_dlc29_vampire_counts_raise_dead" or "raise_dead"))
        return button
    end
    local ctx={character=function()return lord end}
    for _,race in ipairs({"wh_main_sc_vmp_vampire_counts","wh2_dlc11_sc_cst_vampire_coast"}) do
        sc=race
        emit("CharacterSelected",ctx)
        emit("CharacterFinishedMovingEvent",ctx)
        assert(button.off and forces[1].bundles.ulu_morr.ulu_sealed>0)
        location=world[2]
        emit("CharacterFinishedMovingEvent",ctx)
        assert(not button.off and button.text=="Raise the Dead" and not forces[1].bundles.ulu_morr)
        location=r
        emit("CharacterFinishedMovingEvent",ctx)
        assert(button.off)
        emit("CharacterDeselected",ctx)
        assert(not button.off and button.text=="Raise the Dead")
    end
    find_uicomponent=nil
    check("both Raise Dead buttons follow the selected army and restore the original tooltip",not button.off)
end

local function fight(enemy, count, force, defender)
    cm.pending_battle_cache_faction_is_defender=function()return defender end
    function cm:pending_battle_cache_num_attackers()return 1 end
    function cm:pending_battle_cache_num_defenders()return count end
    function cm:pending_battle_cache_get_attacker()return 1,1,"test" end
    function cm:pending_battle_cache_get_defender(i)return 7,force+i-1,enemy end
    local old=cm.pending_battle
    function cm:pending_battle()
        local pb=old(self)
        pb.attacker_won=yes
        return pb
    end
    battle()
    cm.pending_battle=old
end
do
    local rats, changes, where
    local function prepare(a)
        rats, changes, where = {province=100, east=100, west=80}, 0, a
        local function area(k) return {key=function()return k end} end
        -- Several regions can border the same province. Include a self-link too.
        local province=a:province()
        function a:province()return province end
        function province:adjacent_provinces()
            return list({area("east"),area("west"),area("east"),area("province")})
        end
        world[2].province_name=function()return "east" end
        world[3].province_name=function()return "distant" end
        function cm:change_corruption_in_province_by(prov,k,n,source)
            assert(k=="wh3_main_corruption_skaven" and source=="events" and rats[prov])
            assert(n==(prov=="province" and -30 or -20))
            changes=changes+1
            rats[prov]=math.max(0,rats[prov]+n)
        end
        local old, pending=cm.get_faction, cm.pending_battle
        function cm:get_faction(k)
            if k=="mors" then return {subculture=function()return "wh2_main_sc_skv_skaven" end} end
            return old(self,k)
        end
        function cm:pending_battle()
            local pb=pending(self)
            function pb:region_data()return {region=function()return where end} end
            return pb
        end
    end
    r=place("sotek",prepare)
    check("first sacrifice is local",changes==1 and rats.province==70 and site(1).count==1)
    where=world[3]
    fight("mors",1,6)
    where=world[2]
    fight("test",1,6)
    check("distant losses and non-Skaven armies give no sacrifice",changes==1)
    fight("mors",1,7)
    check("second sacrifice leaves neighbouring provinces alone",
        changes==2 and rats.province==40 and site(1).phase=="sotek2")
    fight("mors",1,8)
    check("third sacrifice cleanses the Pit and every neighbour exactly once",
        changes==5 and rats.province==10 and rats.east==80 and rats.west==60 and site(1).phase=="sotek3")
    restore_sites()
    restore_sites()
    check("a saved third stage waits for another defeat",changes==5 and site(1).count==3 and r.level=="ulu_sotek3_1")
    fight("mors",1,9)
    check("fourth sacrifice adds the Chief",changes==8 and rats.province==0 and rats.east==60
        and rats.west==40 and site(1).count==4 and r.level=="ulu_sotek4_1")
    local completed=site(1)
    restore_sites()
    fight("mors",2,10)
    check("two more armies cleanse twice even with zero local corruption and no more upgrades",
        changes==14 and rats.east==20 and rats.west==0 and site(1)==completed and site(1).count==4
        and values.ulu_batch_one.skaven["test/east"]==turn and #dialogs==0)
    cm:remove_faction_foreign_slots_from_region(8,1)
    fight("mors",1,12)
    check("demolition ends the sacrifices",not site(1) and changes==14)

    r=place("sotek",prepare)
    -- Another faction defends against three forces. The duplicate force is a second Lord.
    function cm:pending_battle_cache_num_attackers()return 4 end
    function cm:pending_battle_cache_get_attacker(i)return i,({7,7,8,9})[i],"mors" end
    function cm:pending_battle_cache_num_defenders()return 1 end
    function cm:pending_battle_cache_get_defender()return 5,10,"ally" end
    local original=cm.pending_battle
    function cm:pending_battle()
        local pb=original(self)
        pb.defender_won=yes
        return pb
    end
    battle()
    check("another faction's victory counts each distinct Skaven army and crosses both thresholds",
        site(1).phase=="sotek4" and changes==8 and rats.east==60 and rats.west==40
        and values.ulu_batch_one.skaven["ally/province"]==turn and not values.ulu_batch_one.skaven["test/province"])
end

r=place("workshop")
next_turn(4)
troops(false)
assert(#dialogs==0 and site(1).work~=turn)
troops(true)
assert(site(1).work==turn)
next_turn(4)
assert(#dialogs==0)
next_turn()
choose(0)
next_turn(6)
restore_sites()
check("only completed guns reset the clock and the 3,000 gold endowment survives reload",
    site(1).phase=="guild" and #dialogs==1 and gold==17000)
r=place("workshop")
troops(true)
next_turn(5) choose(1)
troops(true)
check("dismissed engineers leave, subsequent recruits cannot reopen the workshop",not site(1) and gold==20000)
r=place("workshop")
gold=2999 next_turn(5) choose(0)
assert(gold==2999 and dialogs[1]=="ulu_workshop_no0" and site(1).phase=="workshop")
gold=3000 next_turn()
assert(dialogs[2]=="ulu_workshop")
gold=2999 choose(0)
check("the Workshop rechecks funds before charging and defers when the treasury falls",
    site(1).phase=="workshop" and gold==2999 and not site(1).pending)
gold=3000 next_turn() choose(0)
check("exactly 3,000 buys one endowment even with duplicate notifications",site(1).phase=="guild" and gold==0)
r=place("workshop")
gold=2999 next_turn(5) choose(1)
check("letting the engineers go is free even when short of funds",not site(1) and gold==2999)
r=place("workshop")
local after
function cm:callback(fn)after=fn end
next_turn(5) troops(true) after()
check("a final artillery completion on the deadline cancels the warning",#dialogs==0 and site(1).work==turn)

r=place("akshina")
next_turn()
lord.in_settlement=yes roll=true
next_turn()
next_turn()
assert(#cases==2 and cases[1]==5 and cases[2]==20 and traits.wh3_trait_assassins_training==1)
r.owner.at_war_with=yes
local action={character=function()return spy end,garrison_residence=function()return lord end,
    mission_result_success=no,mission_result_critial_success=no}
emit("CharacterGarrisonTargetAction",action) assert(site(1))
action.mission_result_critial_success=yes emit("CharacterGarrisonTargetAction",action)
check("one training roll per Lord and turn, permanent even after a successful attack",not site(1) and traits.wh3_trait_assassins_training==1)

do
    local home=place("akshina")
    local function general(region,inside,trained)
        local c=setmetatable({region=function()return region end, in_settlement=inside, has_trait=trained},{__index=lord})
        local army=setmetatable({general_character=function()return c end},{__index=forces[1]})
        forces[#forces+1]=army
        return c
    end
    world[3].province_name=function()return "elsewhere" end
    general(world[2],yes,no)
    general(world[3],no,no)
    general(home,no,yes)
    next_turn()
    check("Safe House checks serving Lords individually across the province, excluding trained and distant Lords",
          #cases==2 and cases[1]==5 and cases[2]==20 and #dialogs==0)
    local other={name=function()return "other" end}
    spy.faction=function()return other end
    local action={character=function()return spy end, target_character=function()return lord end,
                  mission_result_success=yes,mission_result_critial_success=no}
    emit("CharacterCharacterTargetAction",action)
    assert(site(1))
    function home.owner:at_war_with(side)return side==other end
    action.target_character=function()return forces[2]:general_character() end
    emit("CharacterCharacterTargetAction",action)
    assert(site(1))
    action.target_character=function()return lord end
    emit("CharacterCharacterTargetAction",action)
    next_turn()
    check("a hostile character action closes only the local Safe House and stops training",not site(1) and #cases==2)
end

do
    local seen,broken={},{}
    local enemy={name=function()return "enemy" end}
    local function hidden(side)
        return {faction=function()return side end, is_ambushing=yes}
    end
    local here,near,far=hidden(enemy),hidden(enemy),hidden(enemy)
    local friend=hidden({name=function()return "friend" end})
    local home=place("akshina",function(a)
        function a.owner:at_war_with(side)return side==enemy end
        function a:characters_in_region()return list({lord,spy,here,friend}) end
        function a:adjacent_region_list()return list({world[2]}) end
        world[2].province_name=function()return "other" end
        world[2].characters_in_region=function()return list({near}) end
        world[3].characters_in_region=function()return list({far}) end
        local ksl={name=function()return "Kislev" end,subculture=function()return "wh3_main_sc_ksl_kislev" end,is_dead=no}
        function cm:faction_list()return list({a.owner,ksl}) end
        function cm:make_character_seen_in_shroud(c,side,duration)
            assert(duration==1 and side==(c==lord and "Kislev" or "test"))
            seen[c]=(seen[c] or 0)+1
        end
        function cm:force_character_force_into_stance(c,stance)
            assert(stance=="MILITARY_FORCE_ACTIVE_STANCE_TYPE_DEFAULT")
            broken[c]=true
        end
    end)
    assert(seen[lord]==1)
    training.arrival(site(1),home,lord)
    training.arrival(site(1),home,friend)
    assert(seen[lord]==2 and not seen[friend])
    next_turn()
    check("Kislev sees the owner's army on creation, arrival and turn start for one turn",
          seen[lord]==3 and not seen[spy] and not seen[friend])
    check("Safe House breaks and reveals enemy ambushes across a border but spares friends and distant enemies",
          broken[here] and broken[near] and seen[here]==1 and seen[near]==1
          and not broken[far] and not broken[friend] and not seen[far])
    emit("CharacterSackedSettlement",{garrison_residence=function()return lord end})
    next_turn()
    check("after a sack the Akshina stop reporting and breaking ambushes",
          not site(1) and seen[lord]==3 and seen[here]==1 and seen[near]==1 and #dialogs==0)
end

r=place("manann")
next_turn()
assert(forces[1].bundles.ulu_temple_road.wh_main_effect_force_all_campaign_movement_range==30)
lord.has_region,lord.is_at_sea,lord.has_sea_region=no,yes,yes
local sea="river"
function lord:region_data()return {key=function()return sea end,is_null_interface=no,is_sea=yes} end
local function move() emit("CharacterFinishedMovingEvent",{character=function()return lord end}) end
move()
assert(forces[1].bundles.ulu_manann)
sea="beyond" move()
assert(not forces[1].bundles.ulu_manann)
lord.has_sea_region=no
sea="river" move()
check("Manann protects named deep water when the sea region flag is false",forces[1].bundles.ulu_manann)
function r:settlement()return {is_port=no} end
next_turn()
check("movement at turn start, sea protection follows the fleet and ends on losing port",
      not site(1) and not forces[1].bundles.ulu_manann and not forces[1].bundles.ulu_temple_road)

do
    local home=place("manann")
    local movement="wh_main_effect_force_all_campaign_movement_range"
    local fleet=forces[1].bundles
    world[2].province_name=function()return "abroad" end
    lord.region=function()return world[2]end
    fleet.ulu_passage={[movement]=30}
    world[2].bundles.ulu_passage={[movement]=40}
    restore_sites()
    local earned=fleet.ulu_temple_road
    restore_sites()
    check("Manann migrates a travelling army once and leaves the Burrow region intact",
          earned and earned[movement]==30 and fleet.ulu_temple_road==earned and not fleet.ulu_passage
          and world[2].bundles.ulu_passage[movement]==40)
    next_turn()
    assert(not fleet.ulu_temple_road)
    lord.region=function()return home end
    restore_sites()
    assert(not fleet.ulu_temple_road)
    emit("FactionTurnEnd",{faction=function()return home.owner end})
    assert(fleet.ulu_temple_road[movement]==30)
    lord.region=function()return world[2] end
    emit("CharacterFinishedMovingEvent",{character=function()return lord end})
    check("Manann grants no movement on arrival and keeps the earned bonus across a border",
          fleet.ulu_temple_road[movement]==30)
    emit("CharacterSackedSettlement",{garrison_residence=function()return {region=function()return home end}end})
    restore_sites()
    check("sacking the temple clears the army effect alone",
          not site(1) and not fleet.ulu_temple_road and world[2].bundles.ulu_passage[movement]==40)
end

do
    local home=place("manann")
    local health=1
    function home:settlement()
        return {is_port=yes,port_slot=function()return {has_building=yes,
            building=function()return {percent_health=function()return health end} end} end}
    end
    next_turn()
    assert(site(1) and forces[1].bundles.ulu_temple_road)
    health=0
    next_turn()
    check("a damaged port supports the temple until the port is destroyed",
          not site(1) and not forces[1].bundles.ulu_temple_road)
end

r=place("dragon")
next_turn()
cm:remove_faction_foreign_slots_from_region(8,1)
restore_sites()
next_turn(3) move()
check("early demolition cancels the Blood Dragon countdown and toll",
      #dialogs==0 and not site(1) and not forces[1].bundles.ulu_toll)
r=place("dragon")
move()
next_turn() move()
assert(forces[1].bundles.ulu_toll.wh_main_effect_force_all_campaign_movement_range==-50)
restore_sites()
next_turn() move()
assert(#dialogs==0)
next_turn() move() move()
check("a Lord arriving early cannot bypass the three-turn wait or duplicate the offer",
      #dialogs==1 and dialogs[1]=="ulu_dragon")
choose(1)
check("one tithe releases the slot and lifts the toll",gold==17500 and not site(1) and not forces[1].bundles.ulu_toll)
r=place("dragon")
gold=2499 next_turn(3)
assert(dialogs[1]=="ulu_dragon_no1") choose(1)
move()
assert(#dialogs==1 and gold==2499)
gold=2500 next_turn()
check("a penniless traveller may wait for the next turn",dialogs[2]=="ulu_dragon" and gold==2500)
choose(1)
assert(gold==0 and not site(1))
r=place("dragon")
site(1).offered,site(1).request,site(1).retry=turn,"dragon",turn+1
restore_sites()
next_turn()
check("a deferred offer from an older save keeps its retry date",#dialogs==1)
r=place("dragon")
site(1).pending,site(1).offered,site(1).request="ulu_dragon",turn,"dragon"
restore_sites()
move()
assert(#dialogs==0 and site(1).pending=="ulu_dragon")
next_turn()
check("an older queued offer can be recovered on the next owner turn",#dialogs==1)
r=place("dragon")
do
    local host="wh3_dlc26_vmp_templehof_qb"
    local appearances=0
    local vampire={name=function()return host end,is_dead=yes,is_null_interface=no,at_war_with=no,
        subculture=function()return "wh_main_sc_vmp_vampire_counts" end}
    local old=cm.get_faction
    function cm:get_faction(k)if k==host then return vampire end return old(self,k) end
    function cm:force_declare_war()vampire.at_war_with=yes end
    function cm:get_character_by_cqi()return {has_military_force=yes,military_force=function()
        return {command_queue_index=function()return 71 end} end} end
    function cm:create_force_with_general(_,_,_,_,_,_,subtype,_,_,_,_,_,fn)
        assert(subtype=="wh2_dlc11_vmp_bloodline_blood_dragon")
        appearances=appearances+1
        fn(70)
    end
    r.characters_in_region=function()return list({}) end
    next_turn(3)
    restore_sites()
    assert(#dialogs==0)
    r.characters_in_region=function()return list({lord}) end
    emit("CharacterRecruited",{character=function()return lord end})
    move()
    assert(#dialogs==1)
    choose(0)
    next_turn()
    assert(appearances==1 and #dialogs==1 and site(1).force==71)
    fight(host,1,72)
    troops(false)
    assert(site(1).phase=="dragon" and not r.bundles.ulu_training_keep)
    fight(host,1,71)
    troops(false)
    check("defeating the specific challenger rewards future recruits once",site(1).phase=="keep"
        and r.bundles.ulu_training_keep.wh3_dlc24_unit_stat_bonus_attack==10
        and r.bundles.ulu_training_keep.wh3_dlc24_unit_stat_bonus_defence==10 and not forces[1].bundles.ulu_toll)
end
r=place("dancers")
for i=1,9 do next_turn() end
assert(site(1) and forces[1].bundles.ulu_dancers.wh_main_effect_force_army_campaign_ambush_defence_success_chance==40)
cm.pending_battle_cache_faction_is_defender=no
battle()
assert(site(1))
cm.pending_battle_cache_faction_is_defender=yes
local prior=cm.pending_battle
function cm:pending_battle()
    local pb=prior(self)
    pb.has_contested_garrison,pb.siege_battle,pb.battle_type=no,no,function()return "land_normal" end
    return pb
end
battle()
assert(site(1))
cm.pending_battle=prior
cm.pending_battle_cache_faction_won_battle=no
battle()
check("Wardancers ignore nine turns and field battles, then leave a clearing while we retain the town",
    site(1).phase=="clearing" and r.level=="ulu_clearing_1" and not forces[1].bundles.ulu_dancers and #dialogs==0)

do
    local first = {chaos="chaos_invasion",nagash="nagash_endgame",skaven="skaven_vermintide"}
    local function scenario()
        local r = place("dancers")
        local player = r.owner
        local m = {persistent={active_episodes={end_times={}},finished_episodes={}}, disabled={}, limit=1}
        function m:number_of_allowed_endgames() return self.limit end
        function m.get_episode_table_by_name(name) return {name=name} end
        function m:is_episode_enabled_from_frontend(e) return not self.disabled[e.name] end
        episodes_manager=m
        cm.are_endgame_episodes_allowed = yes
        local notes = {}
        function cm:trigger_incident_with_targets(_, key, _, _, _, _, target)
            if key=="ulu_intro_dancers" then return end
            assert(target==1)
            notes[key]=(notes[key] or 0)+1
        end
        local function warn(key, suffix)
            local event="wh3_dlc29_"..first[key].."_episode_foreshadow_"..(suffix or 1)
            emit("IncidentOccuredEvent",{dilemma=function() return event end,faction=function()return player end})
        end
        return r,m,notes,warn
    end
    do
        local town,m,notes,warn=scenario()
        battle()
        assert(site(1).phase=="clearing" and notes.ulu_farewell==1)
        local initial=#cases
        for _=1,4 do next_turn() end
        assert(#cases-initial==4 and cases[#cases]==1 and site(1).phase=="clearing")
        local q={}
        function cm:callback(fn) q[#q+1]=fn end
        roll=true
        next_turn()
        assert(site(1).reprise==turn and cases[#cases]==1 and #cases==initial+5)
        restore_sites()
        next_turn(0)
        for _,fn in ipairs(q) do fn() end
        assert(#cases==initial+5 and notes.ulu_troupe_returns==1 and site(1).phase=="dancers")
        check("The original troupe returns with its ambush defence and marker, one flat roll per turn across reloads",
            forces[1].bundles.ulu_dancers and town.level=="ulu_dancers_1"
            and MINOR_CULT_REGIONS.town1=="mc_ulu_dancers" and register("dancers").saved_data.status==1)
        battle()
        q={}
        next_turn()
        assert(notes.ulu_farewell==2 and site(1).reprise and #cases==initial+6)
        warn("chaos")
        warn("chaos")
        warn("skaven")
        restore_sites()
        for _,fn in ipairs(q) do fn() end
        check("An opening warning beats a simultaneous return without a duplicate incident",
            notes.ulu_troupe_returns==1 and notes.ulu_dance_chaos==1 and site(1).due==turn+5
            and site(1).phase=="last_dance" and not site(1).reprise and not notes.ulu_dance_skaven)
    end
    do
        local town,m,notes,warn=scenario()
        warn("chaos",2)
        assert(site(1).phase=="dancers")
        for _,k in pairs(first)do m.disabled["episode_"..k]=true end
        warn("nagash")
        assert(site(1).phase=="dancers")
        m.disabled={}
        m.persistent.finished_episodes.episode_chaos_invasion={}
        warn("nagash")
        assert(site(1).phase=="dancers")
        m.persistent.finished_episodes={}
        cm.are_endgame_episodes_allowed=no
        warn("skaven")
        assert(site(1).phase=="dancers")
        cm.are_endgame_episodes_allowed=yes
        local data=values.ulu_batch_one
        local s=site(1)
        data.sites.town1=nil
        warn("nagash")
        data.sites.town1=s
        warn("nagash")
        check("Disabled, exhausted, earlier and follow-up warnings cannot start the Last Dance",site(1).phase=="dancers")
    end
    for _,name in ipairs({"chaos","nagash","skaven"}) do
        for _,cleared in ipairs({true,false}) do
            local town,m,notes,warn=scenario()
            if cleared then battle() end
            m.persistent.active_episodes.end_times[1]="episode_"..first[name]
            warn(name)
            local start=turn
            local g=town.bundles.ulu_loec_watch
            assert(site(1).phase=="last_dance" and site(1).scenario==name and site(1).due==start+5)
            assert(notes["ulu_dance_"..name]==1 and g.wh3_main_effect_building_settlement_initial_supply_points_hidden==2000)
            assert(g.wh3_main_effect_force_army_campaign_siege_attrition_immunity==-1000 and forces[1].bundles.ulu_dancers)
            next_turn(2)
            warn(name)
            restore_sites()
            next_turn(2)
            assert(not site(1).raid and site(1).due==start+5 and notes["ulu_dance_"..name]==1)
            cm:remove_faction_foreign_slots_from_region(8,1)
            restore_sites()
            check(name.." warning from "..(cleared and "the clearing" or "the troupe")..", five turns, preparation demolition cancels",
                not site(1) and not town.bundles.ulu_loec_watch and not forces[1].bundles.ulu_dancers)
        end
    end
    local function invasion(name,blocked)
        local town,m,notes,warn=scenario()
        local player=town.owner
        local host,spawn,orders={}, {}, 0
        local get=cm.get_faction
        local waiting=false
        function cm:get_faction(k)
            if k:find("_qb") then host.key=k return host end
            return get(self,k)
        end
        function host:name() return self.key end
        host.is_null_interface=no
        host.is_human=no
        host.subculture=function()return "wh2_main_sc_skv_skaven" end
        host.is_dead=yes
        host.military_force_list=function()return list({})end
        host.at_war_with=no
        function player:has_effect_bundle(k) return self.rights and self.rights.key==k end
        function cm:force_declare_war(key,other)
            assert(other=="test" and host.key==key)
            host.at_war_with=yes
        end
        function cm:create_force_with_general(owner,units,target,x,y,kind,sub,_,_,_,_,_,callback)
            assert(kind=="general" and target=="town1" and owner==host.key)
            local _,commas=units:gsub(",","")
            assert(commas==18)
            local n=#spawn+1
            local force={command_queue_index=function()return 100+n end}
            local c={faction=function()return host end,military_force=function()return force end,
                is_besieging=no,has_military_force=yes,is_null_interface=no}
            spawn[n]=c
            callback(200+n,100+n)
        end
        function cm:get_character_by_cqi(id) return spawn[id-200] end
        function cm:get_military_force_by_cqi(id) return forces[id] end
        function cm:kill_character(c) assert(c and not c.dead) c.dead=true c.is_null_interface=yes end
        function cm:set_mercenary_pool_unit_scripted_capacity_bonus(u, n, why)
            assert(why=="ulu_glade" and u==player.pool[1]) u.bonus=n
        end
        cm.cai_disable_movement_for_character,cm.replenish_action_points,cm.enable_movement_for_character=noop,noop,noop
        function cm:attack_region(c,key,assault)
            assert(host.at_war_with() and c==spawn[1] and key=="town1" and assault)
            orders=orders+1
        end
        local residence=town:garrison_residence()
        function town:garrison_residence() return residence end
        residence.is_under_siege=function()return waiting end
        local combat={region=town,won=true,fought=true,field=false,attackers=2,owner=true}
        local pending=cm.pending_battle
        function cm:pending_battle()
            local pb=pending(self)
            pb.has_been_fought=function()return combat.fought end
            pb.attacker_won=function()return not combat.won end
            pb.defender_won=function()return combat.won end
            pb.has_contested_garrison=function()return not combat.field end
            pb.siege_battle=no
            pb.battle_type=function()return combat.field and "land_normal" or "settlement_standard" end
            pb.region_data=function()return {region=function()return combat.region end}end
            return pb
        end
        local function force(n)
            return {command_queue_index=function() return n end, is_null_interface=no, has_general=no, bundles={},
                    has_effect_bundle=function(self,k)return self.bundles[k]~=nil end}
        end
        forces[1].is_null_interface=no
        forces[2]=force(2)
        function cm:pending_battle_cache_num_defenders() return 2 end
        function cm:pending_battle_cache_get_defender(i)return 10+i,i,"test" end
        function cm:pending_battle_cache_num_attackers() return combat.attackers end
        function cm:pending_battle_cache_get_attacker(i)
            if combat.other and i==1 then return 300,200,"test" end
            return 200+i,100+i,host.key
        end
        function cm:pending_battle_cache_get_attacker_units() return {} end
        function cm:pending_battle_cache_get_defender_units() return {} end
        function cm:set_region_abandoned(key)assert(key==town:name()) town.ruin=true end
        warn(name)
        if blocked=="siege" then
            waiting=true
            next_turn(5)
            assert(not site(1).raid and not spawn[1])
            waiting=false
        elseif blocked=="terrain" then
            cm.find_valid_spawn_location_for_character_from_settlement=function() return -1,-1 end
            next_turn(5) next_turn() next_turn()
            assert(#spawn==0 and notes.ulu_dance_broken==1 and not site(1))
            return
        end
        next_turn(blocked and 1 or 5)
        assert(#spawn==2 and site(1).raid and not host.at_war_with())
        restore_sites()
        next_turn(0)
        local ctx={faction=function()return host end}
        emit("FactionBeginTurnPhaseNormal",ctx)
        emit("FactionBeginTurnPhaseNormal",ctx)
        assert(orders==1 and #spawn==2)
        return town,host,spawn,combat,notes
    end

    invasion("chaos","terrain")
    do
        local town,other,_,_,notes=invasion("nagash")
        local winner=town.owner
        battle()
        assert(site(1).phase=="glade" and #winner.pool==1 and winner.rights.ulu_loec_encore_charge==1)
        town.owner=other
        emit("RegionFactionChangeEvent",{region=function()return town end})
        winner.rights=nil
        restore_sites()
        restore_sites()
        local winners=values.ulu_batch_one.loec_winners
        check("After losing the Glade only the winner retains Encore, with no replacement or second reward on reload",
            not site(1) and winner.pool[1].bonus==-1 and #winner.pool==1 and notes.ulu_last_step==1
            and winners.test and not winners[other:name()] and winner.rights.ulu_loec_encore_charge==1)
    end
    for _,outcome in ipairs({"victory","loss","sacked","third-party occupation","transferred","destroyed","idle","demolished"}) do
        local town,host,spawn,c,notes=invasion("skaven",outcome=="victory" and "siege")
        local player=town.owner
        local data=values.ulu_batch_one
        local first,second=forces[1].bundles,forces[2].bundles
        if outcome=="victory" then
            c.field=true
            battle()
            assert(not first.ulu_loec_defence and not player.rights and site(1).phase=="last_dance")
            c.field,c.region=false,world[2]
            battle()
            assert(not first.ulu_loec_defence and not player.rights and site(1).phase=="last_dance")
            c.region,c.attackers=town,1
            battle()
            assert(not first.ulu_loec_defence and not player.rights and site(1).phase=="last_dance")
            c.attackers,c.other=2,true
            battle()
            assert(not player.rights)
            c.other,c.fought=false,false
            battle()
            assert(not player.rights)
            c.fought=true
            emit("PendingBattle")
            local a,b=first.ulu_loec_defence,second.ulu_loec_defence
            for _,spell in ipairs({"earth","thorns","dwellers","renewal","despair","encore"})do
                assert(a["ulu_loec_"..spell.."_charge"]==1 and not b["ulu_loec_"..spell.."_charge"])
            end
            assert(a.wh_main_effect_force_stat_melee_defence==10 and b.wh_main_effect_force_stat_ammunition==50
                and a.wh_main_effect_force_stat_leadership==15)
            emit("BattleCompleted")
            emit("BattleCompleted")
            assert(not first.ulu_loec_defence and not second.ulu_loec_defence and not town.bundles.ulu_loec_watch)
            assert(notes.ulu_last_step==1 and data.loec_winners.test and player.rights.ulu_loec_encore_charge==1)
            assert(#player.pool==1 and player.pool[1]:unit_record():key()=="ulu_wef_inf_last_masque")
            assert(spawn[1].dead and spawn[2].dead and site(1).phase=="glade")
            emit("PendingBattle")
            local glade=first.ulu_loec_defence
            assert(glade.ulu_loec_renewal_charge==1 and not glade.ulu_loec_encore_charge
                and not glade.wh_main_effect_force_stat_melee_defence)
            emit("BattleCompleted")
            cm:remove_faction_foreign_slots_from_region(8,1)
            player.rights=nil
            restore_sites()
            check("One designated pair, six shared abilities, two defenders, no field leak, permanent Encore after Glade demolition",
                not site(1) and player.rights.ulu_loec_encore_charge==1 and player.pool[1].bonus==-1 and #player.pool==1)
        else
            if outcome=="destroyed" then
                spawn[1].is_null_interface=yes
                next_turn()
            elseif outcome=="idle" then
                next_turn(3)
            elseif outcome=="demolished" then
                cm:remove_faction_foreign_slots_from_region(8,1)
            elseif outcome=="transferred" then
                town.owner=host
                emit("RegionFactionChangeEvent",{region=function()return town end})
            else
                local after={}
                function cm:callback(fn) after[#after+1]=fn end
                c.won=false
                battle()
                if outcome~="sacked" then
                    town.owner=outcome=="loss" and host or {name=function() return "unrelated" end}
                    emit("RegionFactionChangeEvent",{region=function()return town end})
                end
                for _,fn in ipairs(after) do fn() end
                assert((town.ruin or false)==(outcome~="third-party occupation"),outcome)
            end
            check("No Last Dance reward, no stranded army after "..outcome,not site(1) and not data.loec_winners
                and #player.pool==0 and not player.rights and not first.ulu_loec_defence
                and spawn[2].dead and (spawn[1].dead or outcome=="destroyed"))
        end
    end
    episodes_manager=nil
end

-- Third batch. Test local hiring through the same campaign trigger that
-- the selection button uses. Separate field units from garrison records.
local function prepare(t)
    local p=t.owner
    t.under,t.wall,t.inn=false,true,"wh_main_emp_tavern_1"
    cm.is_processing_battle=no
    function cm:campaign_var_int_value(key)
        return assert(({province_development_max_development_points=5,
            province_development_threshold_calc_points_multiplier=125})[key])
    end
    function p:factions_met() return list(self.contacts or {}) end
    function p:trade_agreement_with(other) return self.trade==other end
    function t:gdp() return self.money or 1000 end
    function t:slot_list()
        return list({{has_building=function() return t.inn~=nil end, type=function()return t.slot_type or "secondary" end, building=function()
            return {name=function()return t.inn end,percent_health=function()return t.hp end,
                effects=function() return list({{key=function()return t.growth_key or "wh_main_effect_province_growth_building" end,
                    scope=function()return t.scope or "region_to_province_own_unseen" end,
                    value=function()return t.growth or 0 end}}) end,
                building_level=function()return t.tier or 2 end} end}})
    end
    function t:settlement()
        return {key=function()return "settlement:"..t.key end, is_port=function()return not t.inland end, is_walled_settlement=function()return t.wall end,
            primary_slot=function()return t:slot_list():item_at(0) end, get_climate=function() return t.climate end}
    end
    local enemy={name=function()return "foe" end,at_war_with=yes,is_null_interface=no,
        subculture=function()return "wh_main_sc_dwf_dwarfs" end,is_dead=no}
    enemy.military_force_list=p.military_force_list
    t.foe=enemy
    p.contacts={enemy}
    forces[1].roster={}
    forces[1].is_null_interface=no
    local function forces_unit_list(self) return list(self.roster) end
    forces[1].unit_list=forces_unit_list
    lord.command_queue_index=function()return 42 end
    cm.get_character_by_cqi=function(_,id) if id==42 then return lord end end
    cm.get_military_force_by_cqi=function(_,id)return forces[id] end
    function cm:grant_unit_to_character(c,key)
        local roster=c:military_force().roster
        t.serial=(t.serial or 0)+1
        local id=t.serial
        roster[#roster+1]={key=key,unit_key=function()return key end,rank=0,hp=100,
            experience_level=function(self)return self.rank end,command_queue_index=function()return id end,
            is_unit_in_set=function(self)return self.art end,
            percentage_proportion_of_full_strength=function(self)return self.hp end}
    end
    function cm:add_experience_to_unit(u,n)u.rank=u.rank+n end
    function cm:set_unit_hp_to_unary_of_maximum(u,n)u.hp=100*n end
    local besieger={is_null_interface=no,command_queue_index=function()return 21 end,has_military_force=yes,military_force=lord.military_force,
        faction=function()return enemy end}
    function t:garrison_residence()
        return {is_under_siege=function()return t.under end,besieging_character=function()return besieger end,
            armed_citizenry_army=function()return {is_null_interface=yes} end,region=function()return t end}
    end
    world[2].ruin,world[3].ruin=true,true
    cm.pending_battle_cache_num_attackers=function()return 0 end
    cm.pending_battle_cache_num_defenders=cm.pending_battle_cache_num_attackers
    cm.get_local_faction_name=function() return "test" end
    cm.force_add_trait=function(_,c,k) traits[k]=(traits[k] or 0)+1 end
end
local function hire(key)
    emit("UITrigger",{trigger=function()return "ulu_hire_42_"..key end,faction_cqi=function()return 1 end})
end
local function finish() emit("FactionTurnEnd",{faction=function()return world[1].owner end}) end
local function row(key)
    cm:grant_unit_to_character(lord,key)
    return forces[1].roster[#forces[1].roster]
end
for _,key in ipairs({"cask","cairn","gyro","zoo","loft","kitchen","arrears","plaque","guardians","brood"}) do
    r=setup()
    prepare(r)
    local c=register(key)
    turn,roll=c.valid_from_turn-1,true
    local old=r.key
    if key=="arrears" then r.key="wh3_main_combi_region_altdorf" end
    if key=="kitchen" then r.inn,r.growth="wh_main_emp_farm_basic_1",20 end
    if key=="cairn" or key=="gyro" then
        -- Initialise the shared campaign record through a normal battle.
        battle()
        local data=values.ulu_batch_one
        data.slain,data.flight={[old]=1},{[old]=1}
        restore_sites()
        assert(not data.slain and data.slayer_provinces.province)
    end
    assert(not c:is_valid())
    turn=turn+1
    assert(c:is_valid()==r.key,key)
    assert(cases[#cases]==c.chance_if_valid)
    assert(not c:is_valid({[r.key]="taken"}))
    if key=="cask" then r.inn="wh_main_emp_farm_basic_1"
    elseif key=="cairn" then
        assert(turn==5 and c.chance_if_valid==10)
        turn=turn+100
        assert(c:is_valid()==r.key)
        r.owner.subculture=function()return "wh_main_sc_grn_greenskins" end
    elseif key=="gyro" then
        assert(turn==5 and c.chance_if_valid==10)
        local d=values.ulu_batch_one
        turn=10
        assert(c:is_valid()==r.key)
        d.flight.town2=8
        world[2].ruin=false
        local rolls=#cases
        assert(c:is_valid() and #cases==rolls+1)
        world[2].ruin=true
        turn=11
        assert(not c:is_valid() and d.slayer_provinces.province)
        d.flight[old]=10
        assert(c:is_valid()==r.key)
        turn=20
    elseif key=="zoo" then
        assert(turn==10 and c.chance_if_valid==5)
        local port=world[2]
        r.inland,r.is_province_capital=true,yes
        port.ruin,port.gdp=false,r.gdp
        cases={}
        local picked=c:is_valid()
        check("an inland capital and a port at 1,000 share one Menagerie roll",
            (picked==r.key or picked==port.key) and #cases==1 and cases[1]==5)
        assert(c:is_valid({[r.key]="taken"})==port.key and #cases==2)
        r.money,port.money=999,999
        assert(not c:is_valid() and #cases==2)
        port.ruin=true
    elseif key=="loft" then
        assert(turn==8 and c.chance_if_valid==5 and #cases==1)
        local other=world[2]
        other.ruin,other.settlement=false,r.settlement
        local winner=c:is_valid()
        check("two tier 2 settlements share one Pigeon Loft roll",
            (winner==r.key or winner==other.key) and #cases==2 and cases[2]==5)
        assert(c:is_valid({[r.key]="taken"})==other.key and #cases==3)
        r.tier=1
        assert(not c:is_valid() and #cases==3)
    elseif key=="kitchen" then
        assert(turn==5 and #cases==1 and cases[1]==5)
        for _,slot in ipairs({"primary","port"}) do
            r.slot_type=slot
            assert(not c:is_valid())
        end
        r.slot_type="secondary"
        r.growth=-10
        assert(not c:is_valid())
        r.inn,r.growth="wh_main_emp_tavern_1",0
        assert(not c:is_valid() and register("cask").condition(r))
        r.growth,r.scope=20,"province_to_province_adjacent"
        assert(not c:is_valid())
        r.scope,r.growth_key=nil,"wh3_main_effect_dummy_block_cth_growth_yin_1"
        assert(not c:is_valid() and #cases==1)
        r.growth_key,r.inn,r.surplus=nil,"another_mods_orchard",5
        local other=world[2]
        prepare(other)
        other.ruin,other.inn,other.growth=false,"wh3_main_cth_growth_yin_3",40
        local winner=c:is_valid()
        check("a port town and another town with Growth share one Kitchen roll",
            (winner==r.key or winner==other.key) and #cases==2 and cases[2]==5)
        r.inn=nil
        assert(c:is_valid()==other.key and #cases==3)
        other.ruin=true
    elseif key=="arrears" then r.key="wh3_main_combi_region_black_fire_pass" assert(not c:is_valid())
        r.key="wh3_main_combi_region_altdorf" r.owner.contacts={}
    elseif key=="plaque" then r.owner.subculture=function()return "wh2_main_sc_lzd_lizardmen" end
    elseif key=="guardians" then r.wall=false
    else r.is_contained_in_region_group=no end
    check(key.." honours the turn, requirements and occupied slot",not c:is_valid())
end

do
    local key="ulu_dwf_inf_caskguard"
    local function regiment_pool(t, key, source)
        prepare(t)
        local f=t.owner
        function f:has_effect_bundle(k) return self.rights and self.rights.key==k end
        function cm:apply_custom_effect_bundle_to_faction(b,who)
            assert(who==f and b.key==source and b.duration==0 and b[source.."_rank"]==9)
            f.rights=b
        end
        function cm:remove_effect_bundle(k,who)
            assert(k==source and who=="test")
            f.rights=nil
        end
        function cm:add_unit_to_faction_mercenary_pool(who,k,pool,n,initial,limit,rate,a,b,c,enabled,group)
            assert(who==f and k==key and group==key and #f.pool==0)
            assert(pool=="wh_dlc04_emp_units_of_renown_pool" and n==1 and initial==100 and limit==1 and rate==.1)
            assert(a=="" and b=="" and c=="" and enabled)
            f.pool[1]={unit_record=function()return {key=function()return k end} end,stock=n,cap=0}
        end
        function cm:set_mercenary_pool_unit_scripted_capacity_bonus(unit,n,why)
            assert(unit==f.pool[1] and why==source and (n==-1 or n==0))
            unit.cap=n
        end
    end

    local function inn(t) regiment_pool(t,key,"ulu_caskguard") end

    for choice=0,1 do
        r=place("cask",inn)
        local owner=r.owner
        next_turn(8)
        assert(#dialogs==0 and gold==20200 and #owner.pool==0 and not owner.rights)
        finish() next_turn() assert(gold==20400 and #owner.pool==0) choose(choice)
        assert(gold==20400)
        next_turn()
        if choice==0 then
            check("Drinking the cask removes the income, grants the trait once and never offers the Caskguard",
                gold==20400 and not site(1) and traits.ulu_toast==1 and #owner.pool==0 and not owner.rights)
        else
            local pool=owner.pool[1]
            check("Rangers’ Rest keeps 200 gold and unlocks one rank 9 Caskguard",
                site(1).phase=="rest" and gold==20600 and pool.stock==1 and owner.rights.ulu_caskguard_rank==9
                and not traits.ulu_toast and not r.bundles.ulu_contract)
            hire("rest")
            assert(#forces[1].roster==0 and gold==20600)
            pool.stock=0
            local guard=row(key)
            restore_sites() restore_sites() next_turn()
            assert(pool.stock==0 and #owner.pool==1 and gold==20800 and pool.cap==0)
            cm:remove_faction_foreign_slots_from_region(8,1)
            next_turn()
            check("Demolition withdraws capacity without removing the fielded Caskguard or refilling their pool",
                not site(1) and gold==20800 and pool.cap==-1 and not owner.rights and pool.stock==0
                and #forces[1].roster==1 and forces[1].roster[1]==guard)
        end
    end

    r=place("cask",inn)
    local owner=r.owner
    local veterans=row("wh_dlc06_dwf_inf_bugmans_rangers_0")
    veterans.rank=5
    site(1).phase,r.level="rest","ulu_rest_1"
    site(1).hired={[tostring(veterans:command_queue_index())]=true}
    r.bundles.ulu_contract={ulu_progress_seats=1}
    restore_sites() restore_sites()
    hire("rest")
    check("Upgrade retires the old local order, retains the hired Rangers and creates one new offer",
        not site(1).hired and not r.bundles.ulu_contract and #owner.pool==1 and owner.pool[1].stock==1
        and #forces[1].roster==1 and forces[1].roster[1]==veterans and veterans.rank==5 and gold==20000)
    r.owner=cm:get_faction("wh3_main_rogue_minor_cults")
    restore_sites()
    check("Losing an inn with an unused offer withdraws it from the previous owner",
        not site(1) and owner.pool[1].cap==-1 and not owner.rights and #forces[1].roster==1)
    local bell="ulu_dwf_veh_bellringers"
    local flights
    local function tower(t)
        regiment_pool(t,bell,"ulu_bellringers")
        t.hp,flights=50,0
        function cm:trigger_incident_with_targets(_,id)
            if id=="ulu_flight" then flights=flights+1 end
        end
    end
    local function complete(t)
        emit("BuildingCompleted",{building=function()return {region=function()return t end} end})
    end
    for _,condition in ipairs({"new","upgrade","repair","guns","full","both","retry"}) do
        r=place("gyro",tower)
        local owner=r.owner
        local saved=site(1)
        assert(#owner.pool==0 and saved.phase=="gyro" and r.bundles.ulu_aviation)
        r.hp=35
        complete(world[2])
        next_turn(15)
        assert(saved.phase=="gyro" and flights==0)
        if condition=="new" then complete(r)
        elseif condition=="upgrade" then r.inn="wh_main_emp_tavern_2"
        elseif condition=="repair" then r.hp=100
        elseif condition=="retry" then
            local add=cm.add_foreign_slot_set_to_region_for_faction
            cm.add_foreign_slot_set_to_region_for_faction=function(self,...)
                self.add_foreign_slot_set_to_region_for_faction=add
            end
            complete(r)
            assert(saved.repaired and saved.phase=="gyro" and flights==0 and #owner.pool==0)
            restore_sites()
        else
            if condition=="full" then for i=1,19 do row("swordsmen") end end
            row("mortar").art=true
            local here=lord.region
            lord.region=function()return world[2] end
            finish()
            assert(saved.phase=="gyro")
            lord.region=here
            if condition=="both" then complete(r) end
        end
        local size=#forces[1].roster
        finish() next_turn()
        complete(r) finish() restore_sites() next_turn(6)
        local pool=owner.pool[1]
        assert(#owner.pool==1 and pool.stock==1 and owner.rights.ulu_bellringers_rank==9)
        hire("airfield")
        check("Landing Ground, one incident and no free delivery or deadline, "..condition,
            flights==1 and saved.phase=="airfield" and not saved.buildings and not saved.repaired
            and not saved.reserve and #forces[1].roster==size and #dialogs==0 and gold==20000)
        pool.stock=0
        local guard=row(bell)
        restore_sites() next_turn()
        cm:remove_faction_foreign_slots_from_region(8,1)
        next_turn()
        assert(not site(1) and pool.cap==-1 and not owner.rights and not r.bundles.ulu_aviation)
        assert(pool.stock==0 and forces[1].roster[size+1]==guard)
    end
    for _,pending in ipairs({true,false}) do
        r=place("gyro",tower)
        local owner,s=r.owner,site(1)
        s.phase,r.level="airfield","ulu_airfield_1"
        if pending then
            s.reserve=turn+4
            r.bundles.ulu_hangar={ulu_progress_reserve=1}
        else row("wh_main_dwf_veh_gyrocopter_1") end
        restore_sites() restore_sites() hire("airfield") next_turn(9)
        assert(not r.bundles.ulu_hangar and not s.reserve and flights==0 and #owner.pool==1)
        assert(#forces[1].roster==(pending and 0 or 1))
        r.owner=cm:get_faction("wh3_main_rogue_minor_cults")
        restore_sites()
        check("Old Landing Ground, no replay or recruitment after transfer, pending "..tostring(pending),
            not site(1) and owner.pool[1].cap==-1 and not owner.rights)
    end

end

r=place("cairn",prepare)
hire("cairn")
assert(gold==20000)
r.owner.subculture=function()return "wh_main_sc_dwf_dwarfs" end
for i=1,4 do hire("cairn") end
check("old instant orders cannot hire Slayers",gold==20000 and #forces[1].roster==0)
do
    assert(r.source and r.source:slots():item_at(0):building()=="ulu_cairn_muster")
    site(1).hired={["999"]=true}
    local original=r.source
    restore_sites()
    assert(site(1) and not site(1).hired and original==r.source)
    assert(r.bundles.ulu_contract.ulu_cairn_muster==2.5)
    prepare(world[2])
    world[2].ruin=false
    world[2].inn="wh_main_dwf_slayer_1"
    restore_sites()
    assert(not r.source and r.bundles.ulu_contract.ulu_cairn_muster==5)
    world[2].inn=nil
    restore_sites()
    check("a neighbouring Slayer shrine takes over recruitment without a duplicate",r.source~=nil)
    r.owner.subculture=function()return "wh3_dlc23_sc_chd_chaos_dwarfs" end
    restore_sites()
    check("an excluded owner loses a legacy cairn without paying",not site(1) and gold==20000
        and not r.source and not r.bundles.ulu_contract)
end
do
    r=place("cairn",prepare)
    local s=site(1)
    local d=values.ulu_batch_one
    d.hunts={cairn={owner=s.owner,region=s.key,force=552,host="foe"}}
    s.deployed=true
    cm:remove_faction_foreign_slots_from_region(8,1)
    check("demolishing the cairn closes the hunt and removes the owner’s source",not site(1)
        and not r.source and not d.hunts.cairn and not traits.ulu_hunter)
end
for _,n in ipairs({0,-1,-50,-51}) do
    r=place("zoo",function(t)
        prepare(t)
        t.bundles.ulu_contract={ulu_progress_risk=25}
    end)
    assert(not r.bundles.ulu_contract)
    assert(gold==20000 and not site(1).paid_turn)
    r.co=n
    cases={}
    next_turn()
    local chance=n==0 and 0 or n < -50 and 25 or 10
    check("menagerie receipts and event at "..n,gold==20200 and site(1).paid_turn==turn
        and r.bundles.ulu_menagerie.ulu_progress_risk==chance
        and #cases==(chance==0 and 0 or 1) and (chance==0 or cases[1]==chance))
    restore_sites()
    emit("FactionTurnStart",{faction=function()return r.owner end})
    assert(gold==20200 and #cases==(chance==0 and 0 or 1))
    next_turn()
    assert(gold==20400)
end

do
    local empire={subculture=function()return "wh_main_sc_emp_empire" end,is_dead=no}
    local function partner(t,race)
        prepare(t)
        t.owner.subculture=function()return race end
        function cm:faction_list() return list({t.owner,empire}) end
    end
    for _,race in ipairs({"wh_main_sc_dwf_dwarfs","wh_main_sc_brt_bretonnia","wh3_main_sc_ksl_kislev"}) do
        r=setup()
        partner(r,race)
        local loft=register("loft")
        turn,roll=8,true
        assert(not loft:is_valid())
        r.owner.trade,empire.is_dead=empire,yes
        assert(not loft:is_valid() and #cases==0)
        empire.is_dead=no
        assert(loft:is_valid()==r.key and #cases==1)
    end
    r=setup()
    partner(r,"wh3_main_sc_cth_cathay")
    r.owner.trade,roll=empire,true
    check("Loft trade eligibility requires a living Empire partner and an eligible race",
        not register("loft"):is_valid() and #cases==0)

    r=place("loft",function(t)
        partner(t,"wh_main_sc_dwf_dwarfs")
        t.owner.trade=empire
    end)
    r.owner.trade=nil
    next_turn()
    assert(site(1) and r.bundles.ulu_birds.ulu_loft_charge==1)
    local recruit={character=function()return spy end}
    emit("CharacterRecruited",{character=function()return lord end})
    spy.region=function()return world[2] end
    world[2].province_name=function()return "outside" end
    emit("CharacterRecruited",recruit)
    assert(not traits.ulu_bird)
    world[2].province_name=r.province_name
    emit("CharacterRecruited",recruit)
    restore_sites()
    emit("CharacterRecruited",recruit)
    check("a provincial Hero trains once after the trade agreement ends",traits.ulu_bird==1)

    r.under=true
    local victim,weak,dead=row("swordsmen"),row("spearmen"),row("archers")
    victim.hp,weak.hp,dead.hp=60,6,0
    roll=true
    next_turn()
    assert(victim.hp==50 and weak.hp==1 and dead.hp==0 and r.hp==100)
    r.hp,roll=75,false
    next_turn()
    assert(victim.hp==50 and weak.hp==1 and r.hp==50)
    r.under=false
    next_turn()
    check("one roll per besieged turn, exclusive damage, no roll after relief",
        table.concat(cases,",")=="80,80" and r.hp==50 and victim.hp==50)
    emit("CharacterSackedSettlement",{garrison_residence=function()return r:garrison_residence()end})
    check("sacking ends the Loft's defence but leaves a trained Hero",
        traits.ulu_bird==1 and not site(1) and not r.slot and not r.bundles.ulu_birds)
    traits.ulu_bird=nil
    emit("CharacterRecruited",recruit)
    assert(not traits.ulu_bird)
    r=place("loft",prepare)
    r.under=true
    next_turn(0)
    assert(#cases==0)
    cm:remove_faction_foreign_slots_from_region(8,1)
    emit("CharacterRecruited",recruit)
    next_turn()
    check("no discovery-turn siege roll or training after demolition",
        #cases==0 and not r.bundles.ulu_birds and not site(1) and not traits.ulu_bird)
end

do
    r=place("kitchen",prepare)
    local patient, calls=row("patient"),{}
    function cm:trigger_incident_with_targets(_,key) calls[#calls+1]=key end
    patient.hp=75
    next_turn(0)
    assert(site(1).count==0 and not r.bundles.ulu_pantry.ulu_progress_stock)
    r.inn=nil
    local visitors={}
    function r:characters_in_region() return list(visitors) end
    next_turn()
    local remote=setmetatable({region=function() return world[2] end},{__index=lord})
    local guest=setmetatable({faction=function() return r.foe end},{__index=lord})
    visitors={spy,remote,guest}
    next_turn()
    check("an empty region, a Hero, a distant Lord and a visiting army leave the spit empty",site(1).count==0)
    visitors={lord}
    next_turn()
    patient.hp=100
    next_turn()
    assert(site(1).count==1)
    patient.hp=75
    visitors={lord,setmetatable({command_queue_index=function() return 43 end},{__index=lord})}
    next_turn()
    restore_sites()
    check("two injured armies at the Kitchen earn just one joint",site(1).count==2 and site(1).phase=="kitchen")
    visitors={lord}
    next_turn()
    restore_sites()
    assert(site(1).phase=="regulars" and site(1).count==0 and not site(1).stock)
    assert(r.bundles.ulu_pantry.wh_main_effect_force_all_campaign_replenishment_rate==20)
    assert(not r.bundles.ulu_pantry.ulu_progress_stock and #calls==1 and calls[1]=="ulu_feast")
    row("wh3_main_ogr_inf_maneaters_3") -- unrelated unit, never occupies a place
    for i=1,8 do next_turn() end
    assert(#calls==3 and calls[2]=="ulu_dinner" and calls[3]=="ulu_dinner")
    assert(site(1).stock==2 and site(1).count==0 and r.bundles.ulu_pantry.ulu_progress_stock==2)
    for i=3,20 do row("filler") end
    hire("regulars")
    assert(site(1).stock==2)
    for i=3,20 do table.remove(forces[1].roster) end
    hire("regulars")
    restore_sites()
    assert(site(1).stock==1 and r.bundles.ulu_pantry.ulu_progress_stock==1)
    lord.region=remote.region
    hire("regulars")
    assert(site(1).stock==1 and #forces[1].roster==3)
    lord.region=function() return r end
    hire("regulars") hire("regulars")
    next_turn()
    assert(site(1).count==0 and #forces[1].roster==4 and not r.bundles.ulu_pantry.ulu_progress_stock)
    table.remove(forces[1].roster)
    next_turn()
    assert(site(1).count==1)
    next_turn() next_turn()
    assert(site(1).stock==1)
    cm:remove_faction_foreign_slots_from_region(8,1)
    hire("regulars")
    check("the Kitchen survives the farm, tracks only its own hires and leaves troops on demolition",
        not site(1) and not r.bundles.ulu_pantry and #forces[1].roster==3 and gold==20000)
end
do
    local enemy = "wh2_main_effect_force_enemy_campaign_movement_range"
    r=setup()
    prepare(r)
    local c=register("arrears")
    turn,roll=15,true
    r.key="wh3_main_combi_region_khemri"
    world[2].key="wh3_main_combi_region_chupayotl"
    world[3].key="wh3_main_combi_region_montfort"
    local before=#cases
    check("The Toll makes one 5% roll across three new crossings",c:is_valid() and #cases==before+1 and cases[#cases]==5)
    assert(not c:is_valid({[r.key]=true,[world[2].key]=true,[world[3].key]=true}))
    r.key,world[2].key,world[3].key="wh3_main_combi_region_eilhart","wh3_main_combi_region_great_skull_lakes","wh3_main_combi_region_unicorn_gate"
    assert(not c:is_valid() and #cases==before+1)

    r=place("arrears",prepare)
    assert(site(1).count==0 and gold==20000 and r.bundles.ulu_bridge_road[enemy]==-50)
    for _,sample in ipairs({{0,0},{-50,0},{4,2},{1200,482},{8,485}}) do
        r.money=sample[1]
        next_turn()
        assert(site(1).count==sample[2] and gold==20000-sample[2])
        assert(r.bundles.ulu_account.ulu_progress_paid==sample[2])
    end
    local gone={subculture=r.foe.subculture,is_dead=yes}
    r.owner.contacts={gone,r.foe}
    site(1).moving={1,9000}
    forces[1].bundles.ulu_crossing={}
    forces[1].bundles.ulu_temple_road={}
    r.bundles.ulu_bridge_road=nil
    restore_sites()
    assert(not forces[1].bundles.ulu_crossing and not site(1).moving and forces[1].bundles.ulu_temple_road)
    next_turn()
    check("The Toll upgrades old movement without losing the account or other bonuses",
        r.bundles.ulu_bridge_road[enemy]==-50 and site(1).count==488 and gold==19512)
    r.owner.contacts={gone}
    next_turn()
    check("The last living contact ends collection before the next charge",
        not site(1) and not r.bundles.ulu_account and not r.bundles.ulu_bridge_road and gold==20000 and #dialogs==0)
end
for choice=0,2 do
    r=place("arrears",prepare)
    r.money=1200
    next_turn() next_turn() next_turn() next_turn()
    assert(gold==18080 and site(1).count==1920)
    if choice==2 then
        r.owner.contacts={}
        next_turn()
        check("the last Dwarf's death refunds just the deductions",not site(1) and gold==20000)
    else
        next_turn()
        assert(gold==18000 and site(1).count==2000)
        assert(#dialogs==1 and site(1).pending=="ulu_arrears")
        restore_sites()
        choose(choice) next_turn()
        check("Toll payment and decision once, branch "..choice,gold==(choice==0 and 18000 or 22000)
            and site(1).phase==(choice==0 and "tollhouse" or "bridge"))
        r.owner.contacts={}
        restore_sites()
        next_turn()
        local road=r.bundles.ulu_bridge_road
        assert(road and not r.bundles.ulu_account and #dialogs==1)
        assert(road.wh2_main_effect_force_enemy_campaign_movement_range==(choice==0 and -50 or nil))
        assert(road.wh2_main_effect_force_own_campaign_movement_range==(choice==1 and 30 or nil))
        cm:remove_faction_foreign_slots_from_region(8,1)
        next_turn()
        assert(not site(1) and not r.bundles.ulu_bridge_road and gold==(choice==0 and 18000 or 22000))
    end
end
do
    local relations="wh2_main_faction_political_diplomacy_mod_technology_lizardmen"
    local priest="wh2_main_lzd_skink_priest_heavens"
    local function learn(name, faction)
        emit("ResearchCompleted",{faction=function()return faction or r.owner end,technology=function()return name end})
    end
    local function progress(n)
        local letters=r.bundles.ulu_letters
        assert(site(1).count==n and letters.ulu_progress_learned==n)
        if n==0 then assert(letters[relations]==nil) else assert(letters[relations]==-10*n) end
    end
    for choice=0,1 do
        r=place("plaque",prepare)
        learn("a",r.foe) progress(0)
        learn("a") progress(1)
        restore_sites()
        learn("a") progress(1)
        learn("b") progress(2)
        assert(#dialogs==0)
        learn("c") progress(3)
        restore_sites()
        learn("d") progress(3)
        assert(#dialogs==1 and site(1).pending=="ulu_plaque")
        local lookup,spawn=cm.get_faction,cm.find_valid_spawn_location_for_character_from_settlement
        function cm:get_faction(k)
            if k:find("_lizardmen_") then return r.foe end
            return lookup(self,k)
        end
        cm.find_valid_spawn_location_for_character_from_settlement=function()return -1,-1 end
        choose(choice)
        restore_sites()
        learn("e") next_turn()
        assert(#dialogs==1 and not site(1).pending and not site(1).request and not grants[priest])
        cm.find_valid_spawn_location_for_character_from_settlement=spawn
        if choice==0 then
            assert(site(1).phase=="embassy" and not r.bundles.ulu_letters)
            next_turn() restore_sites() next_turn()
            check("The Embassy retries a blocked Priest only until the first successful placement",
                grants[priest]==1 and not r.bundles.ulu_letters and #dialogs==1)
        else
            progress(3)
            check("The Plaque retains its current penalty without asking again while the expedition waits",
                site(1).must_spawn and site(1).phase=="plaque")
        end
        cm:remove_faction_foreign_slots_from_region(8,1)
        learn("f") next_turn()
        assert(not site(1) and not r.bundles.ulu_letters and #dialogs==1)
    end
end

for _,tomb in ipairs({false,true}) do
    r=place("guardians",function(q)
        prepare(q)
        if tomb then function q.owner:subculture() return "wh2_dlc09_sc_tmb_tomb_kings" end end
    end)
    local function guardians(phase)
        assert(site(1).phase==phase)
        local watch=r.bundles.ulu_watch
        if not tomb or not r.wall then assert(not watch) return end
        assert(watch.wh2_dlc09_effect_unit_cap_tmb_mon_ushabti_0==2)
        assert(watch.wh2_dlc09_effect_unit_cap_tmb_mon_ushabti_1==2)
        assert(not watch.wh2_dlc09_effect_unit_cap_tmb_mon_tomb_scorpion_0)
    end
    local base,count,won,contested=cm.pending_battle,0,true,true
    function cm:trigger_incident_with_targets(_,key)
        if key=="ulu_woken" then count=count+1 end
    end
    function cm:pending_battle()
        local pb=base(self)
        pb.defender_won=function() return won end
        pb.has_contested_garrison=function() return contested end
        return pb
    end
    next_turn() guardians("guardians")
    r.under=true next_turn() guardians("silent")
    restore_sites() guardians("silent")
    cm.pending_battle_cache_faction_is_defender=no
    battle() guardians("silent")
    cm.is_processing_battle=yes
    r.under=false
    cm.test_timers.ulu_guardians_siege()
    guardians("silent")
    cm.is_processing_battle=no
    cm.test_timers.ulu_guardians_siege()
    guardians("guardians")
    assert(not cm.test_timers.ulu_guardians_siege)
    r.under=true next_turn() guardians("silent")
    finish() guardians("guardians")
    assert(not cm.test_timers.ulu_guardians_siege)
    cm.pending_battle_cache_faction_is_defender=yes
    r.under=false next_turn()
    contested=false battle()
    contested,won=true,false battle()
    r.wall=false
    emit("BuildingDemolished",{garrison_residence=function() return {region=function()return r end} end})
    guardians("silent")
    won=true battle()
    assert(count==0 and not site(1).awake)
    r.wall=true next_turn() guardians("guardians")
    battle() battle() guardians("awake")
    r.wall=false next_turn() guardians("silent")
    restore_sites() guardians("silent")
    r.wall=true r.under=true next_turn() guardians("awake")
    restore_sites() battle() guardians("awake")
    check("one successful defence, sally and wall repair, Tomb Kings "..tostring(tomb),count==1)
end
do
    local function pens(n)
        local s,b=site(1),r.bundles.ulu_tunnels
        assert(s.count==n and b.ulu_progress_broods==n and not s.hatch)
        assert(b.wh_main_effect_province_growth_building==(n>0 and -20*n or nil))
    end
    local function gain(total,q)
        r.surplus=total
        emit("RegionGainedDevelopmentPoint",{region=function() return q or r end})
    end
    local function spend(total)
        r.surplus=total
        emit("BuildingConstructionIssued",{garrison_residence=function()return {
            region=function()return world[2] end} end})
    end
    for n=0,3 do
        r=place("brood", function(t) prepare(t) t.surplus=n end)
        local enemy,wounded=row("swordsmen"),row("injured")
        wounded.hp=3
        local reports={}
        function cm:trigger_incident_with_targets(_,key) reports[#reports+1]=key end
        pens(n)
        next_turn(4) pens(n)
        r.under=true
        local ctx={region=function()return r end,character=function()return r:garrison_residence():besieging_character() end}
        emit("CharacterBesiegesSettlement",ctx)
        pens(0)
        assert(#reports==(n==0 and 0 or 1) and reports[1]==({ "ulu_loose","ulu_loose_two","ulu_loose_three" })[n])
        assert(math.abs(wounded.hp-(n>0 and 1 or 3))<0.001)
        gain(n+1, world[2])
        gain(n+1)
        restore_sites()
        next_turn()
        emit("CharacterBesiegesSettlement",ctx)
        pens(1)
        check(n.." broods, no repeat damage",math.abs(enemy.hp-(100-n*8))<0.001)
        r.under=false
        cm.test_timers.ulu_cattle_shed_siege()
        assert(not site(1).siege and not cm.test_timers.ulu_cattle_shed_siege)
        r.under=true
        emit("CharacterBesiegesSettlement",ctx)
        assert(math.abs(enemy.hp-(92-n*8))<0.001)
    end
    r=place("brood",prepare)
    gain(2)
    local attacker=row("direct-assault")
    local battle=cm:pending_battle()
    battle.has_attacker=yes
    battle.attacker=function()return r:garrison_residence():besieging_character()end
    cm.pending_battle=function()return battle end
    cm.pending_battle_cache_faction_is_defender=no
    emit("PendingBattle",{}) pens(2)
    cm.pending_battle_cache_faction_is_defender=yes
    emit("PendingBattle",{}) pens(0)
    cm.is_processing_battle=yes
    cm.test_timers.ulu_cattle_shed_siege()
    gain(3)
    emit("PendingBattle",{}) pens(1)
    check("Direct assault hits the hostile attacker once and holds late broods",math.abs(attacker.hp-84)<0.001)
    cm:remove_faction_foreign_slots_from_region(8,1)
    gain(4)
    assert(not cm.test_timers.ulu_cattle_shed_siege and not site(1) and not r.bundles.ulu_tunnels)
    r=place("brood",prepare)
    world[2].province_name=function()return "elsewhere" end
    gain(1,world[2]) pens(0)
    world[2].province_name=r.province_name
    world[2].owner={name=function()return "rival"end}
    gain(1,world[2]) pens(0)
    world[2].owner=r.owner
    gain(2,world[2]) pens(2)
    spend(1) pens(2)
    local expire
    cm.callback=function(_,fn) expire=fn end
    emit("RegionBuildingCancelled",{slot=function()return {
        name=function()return "primary"end,region=function()return world[2]end}end})
    gain(2) pens(2)
    expire()
    spend(0) gain(1) pens(3)
    gain(3) pens(3)
    assert(r.surplus==3)
    hire("colossal") pens(3)
    r.owner.subculture=function()return "wh_main_sc_grn_greenskins" end
    hire("colossal") pens(0)
    assert(#forces[1].roster==1)
    site(1).hatch,site(1).surplus=turn+1,nil
    restore_sites() next_turn() gain(3) pens(0)
    spend(0) gain(3) pens(3)
    hire("colossal") hire("brood")
    check("One Colossal Squig across reload, Herd still available",site(1).count==2 and #forces[1].roster==2)
    check("Provincial gains count once, no free brood on a cancellation or an old hatch date",true)
    table.remove(forces[1].roster,1)
    gain(5) pens(3)
    hire("colossal") pens(0)
    assert(site(1).excess==nil)
    local old_common,rate=common,2000
    common={get_context_value=function(typ,k,field)
        assert(typ=="CcoCampaignSettlement" and k=="settlement:town1")
        assert(field=="FactionProvinceManagerContext.GrowthFactorList.Sum(IntValue)")
        return rate
    end}
    finish() pens(0)
    for _,v in ipairs({-5,0,1874}) do rate=v next_turn() finish() finish() pens(0) end
    assert(site(1).excess==1874)
    restore_sites()
    rate=1 next_turn() finish() pens(1)
    rate=1900 next_turn() finish() pens(2)
    assert(site(1).excess==25)
    spend(4)
    assert(not site(1).excess)
    gain(5) pens(3)
    hire("brood") hire("brood") pens(1)
    rate=5000 next_turn() finish() pens(3)
    assert(not site(1).excess)
    for i=#forces[1].roster+1,20 do row("infantry") end
    hire("brood") pens(3)
    common=old_common
    check("Capped Growth, one turn per credit, save at 1874, no banking while full, no charge for failed hires",true)
end

-- Capture a reinforcing Dwarf army before any location exists. A routed
-- Slayer still has its original ID. Only a destroyed unit opens a cairn.
r=setup() prepare(r)
local survivor=row("wh_main_dwf_inf_slayers")
survivor.hp=3
local base=cm.pending_battle
local old_faction=cm.get_faction
cm.get_faction=function(self,k) if k=="foe" then return r.foe end return old_faction(self,k) end
local function won()
    local pb=base(cm)
    pb.defender_won=yes
    return pb
end
cm.pending_battle=won
cm.pending_battle_cache_num_attackers=function()return 2 end
cm.pending_battle_cache_get_attacker=function(_,i) if i==1 then return 0,777,"test" end return 10,1,"foe" end
cm.pending_battle_cache_get_attacker_units=function(_,i)
    if i==1 then return {} end
    return {{unit_key=survivor:unit_key(),unit_cqi=survivor:command_queue_index()},
        {unit_key="wh_main_dwf_veh_gyrocopter_1",unit_cqi=928}}
end
battle()
assert(values.ulu_batch_one.flight.town1==turn and not values.ulu_batch_one.slayer_provinces)
do
    local d=values.ulu_batch_one
    local cached=cm.pending_battle_cache_get_attacker_units
    local defenders=cm.pending_battle_cache_num_defenders
    local defender,roster=cm.pending_battle_cache_get_defender,cm.pending_battle_cache_get_defender_units
    local original_turn=turn
    -- A Dwarf reinforcing either side counts, even when the aircraft no
    -- longer exists. An Empire army fielding the same aircraft does not.
    cm.pending_battle_cache_num_defenders=cm.pending_battle_cache_num_attackers
    cm.pending_battle_cache_get_defender=cm.pending_battle_cache_get_attacker
    for _,key in ipairs({"wh_main_dwf_veh_gyrocopter_0","wh_main_dwf_veh_gyrocopter_1",
        "wh_main_dwf_veh_gyrocopter_0_malakai","wh_main_dwf_veh_gyrocopter_1_malakai",
        "wh_main_dwf_veh_gyrocopter_1_grudge_reward","ulu_dwf_veh_bellringers",
        "wh_main_dwf_veh_gyrobomber","wh_main_dwf_veh_gyrobomber_malakai"}) do
        local function aircraft() return {{unit_key=key,unit_cqi=932}} end
        d.flight={}
        turn=1
        cm.pending_battle_cache_get_attacker_units=function(_,i) return i==1 and aircraft() or {} end
        cm.pending_battle_cache_get_defender_units=function()return {} end
        battle()
        assert(not d.flight.town1,key)
        cm.pending_battle_cache_get_attacker_units=function(_,i) return i==2 and aircraft() or {} end
        battle()
        local valid=not key:match("gyrobomber")
        assert(d.flight.town1==(valid and 1 or nil),key)
        turn=6
        cm.pending_battle_cache_get_defender_units=cm.pending_battle_cache_get_attacker_units
        cm.pending_battle_cache_get_attacker_units=function()return {} end
        battle()
        assert(d.flight.town1==(valid and 6 or nil) and not d.flight.town2,key)
    end
    check("Gyrocopter variants, both sides, a refreshed date and no Gyrobomber or foreign carrier",true)
    cm.pending_battle_cache_num_defenders=defenders
    cm.pending_battle_cache_get_defender,cm.pending_battle_cache_get_defender_units=defender,roster
    cm.pending_battle_cache_get_attacker_units=cached
    turn=original_turn
end
forces[1].roster={}
battle()
check("Dwarf reinforcements, Gyrocopter participation and a dead Slayer",values.ulu_batch_one.slayer_provinces.province)
do
    local d=values.ulu_batch_one
    local cult=register("cairn")
    for _,key in ipairs({"wh_main_dwf_inf_slayers","wh2_dlc10_dwf_inf_giant_slayers",
        "wh_dlc06_dwf_inf_dragonback_slayers_0","wh3_dlc25_dwf_inf_slayers_grudge_unit",
        "wh3_dlc25_dwf_inf_slayer_pirates","wh3_dlc25_dwf_inf_slayer_pirates_ror",
        "wh3_dlc25_dwf_inf_doomseekers","wh3_dlc25_dwf_inf_doomseekers_ror",
        "wh3_dlc25_dwf_cha_daemon_slayer","wh3_dlc25_dwf_cha_dragon_slayer","wh3_dlc25_dwf_art_goblin_hewer"}) do
        turn=1
        d.slayer_provinces=nil
        cm.pending_battle_cache_get_attacker_units=function(_,i)
            if i==1 then return {} end
            return {{unit_key=key,unit_cqi=8796}}
        end
        battle()
        assert((d.slayer_provinces~=nil)==(key:match("_inf_")~=nil),key)
    end
    turn,roll,d.slayer_provinces=5,true,{province=true}
    local prior=r.owner.subculture
    for _,race in ipairs({"wh_main_sc_chs_chaos","wh3_main_sc_dae_daemons","wh3_main_sc_kho_khorne",
         "wh3_main_sc_nur_nurgle","wh3_main_sc_tze_tzeentch","wh3_main_sc_sla_slaanesh",
         "wh_dlc03_sc_bst_beastmen","wh_dlc08_sc_nor_norsca","wh3_dlc23_sc_chd_chaos_dwarfs",
         "wh2_main_sc_skv_skaven","wh_main_sc_grn_greenskins"}) do
        r.owner.subculture=function()return race end
        assert(not cult:is_valid(),race)
    end
    r.owner.subculture=prior
    local before=#cases
    assert(cult:is_valid() and #cases==before+1 and cases[#cases]==10)
    check("only Slayer regiments qualify and all eleven blocked owners skip the roll",true)
    d.slayer_provinces=nil
    cm.pending_battle_cache_num_defenders=cm.pending_battle_cache_num_attackers
    cm.pending_battle_cache_get_defender=cm.pending_battle_cache_get_attacker
    cm.pending_battle_cache_get_defender_units=function(_,i)
        if i==2 then return {{unit_key="wh2_dlc10_dwf_inf_giant_slayers",unit_cqi=1111}} end
        return {}
    end
    cm.pending_battle_cache_num_attackers=function()return 1 end
    cm.pending_battle_cache_get_attacker=function()return 20,999,"other" end
    local get_faction=cm.get_faction
    local other={subculture=function()return "wh_main_sc_grn_greenskins" end}
    function cm:get_faction(key)
        if key=="other" then return other end
        return get_faction(self,key)
    end
    battle()
    check("A destroyed Giant Slayer regiment in the winning defending reinforcements also counts",
        d.slayer_provinces and d.slayer_provinces.province)

end

r=setup() prepare(r)
roll=true
local function culture(s)return function()return s end end
local def=r.owner
local emp={subculture=def.subculture,is_dead=no}
local lzd={subculture=culture("wh2_main_sc_lzd_lizardmen"),is_dead=no}
function cm:faction_list() return list({def,emp,lzd}) end
r.is_contained_in_region_group=no
def.subculture=culture("wh_main_sc_dwf_dwarfs")
assert(not register("loft"):is_valid())
def.trade=emp
assert(register("loft"):is_valid())
assert(not register("plaque"):is_valid())
def.trade=lzd
assert(register("plaque"):is_valid())
r.inland=true
assert(not register("plaque"):is_valid() and not register("zoo"):is_valid())
r.is_province_capital=yes
assert(register("zoo"):is_valid())
r.is_province_capital=no
r.climate="climate_mountain"
assert(register("brood"):is_valid())
r.climate="climate_temperate"
assert(not register("brood"):is_valid())
function r:adjacent_region_list() return list({world[2]}) end
world[2].owner={subculture=culture("wh_main_sc_grn_greenskins")}
assert(not register("brood"):is_valid())
world[2].ruin=false
world[2].owner.is_null_interface=no
world[2].owner.is_human=no
assert(register("brood"):is_valid())
r.key="wh3_main_combi_region_altdorf"
assert(not register("arrears"):is_valid())
def.subculture=culture("wh2_main_sc_def_dark_elves")
assert(register("arrears"):is_valid())
check("contact, race exclusions, live neighbours and trade partners",
    not register("loft"):is_valid() and not register("cask"):is_valid() and not register("kitchen"):is_valid())

local function test_hunt(kind,trait,cause)
    -- The Menagerie closes on escape. Its hunt must still pay out even if
    -- a different building has since occupied the same town.
    r=place(kind=="cairn" and "cairn" or "tank",prepare)
    local record=values.ulu_batch_one
    local lookup=cm.get_faction
    cm.get_faction=function(self,k) if k=="foe" then return r.foe end return lookup(self,k) end
    site(1).deployed=true
    record.hunts={[kind]={owner="test",host="foe",force=55,region="town1"}}
    cm.pending_battle=won
    cm.pending_battle_cache_num_attackers=function()return 1 end
    cm.pending_battle_cache_num_defenders=function()return 1 end
    cm.pending_battle_cache_get_attacker=function()return 100,55,"foe" end
    cm.pending_battle_cache_get_defender=function()return 42,1,cause=="third party" and "elsewhere" or "test" end
    if cause=="wounded" then
        row("slayers")
        cm.get_military_force_by_cqi=function()return forces[1] end
    end
    if cause=="target lost" then next_turn() else battle() end
    local expected=kind=="zoo" and "tank" or cause=="winner" and "oath" or "cairn"
    check("the tracked "..kind.." hunt, "..cause,(not not record.hunts[kind])==(cause=="wounded")
        and site(1).phase==expected and (traits[trait]==1)==(cause=="winner"))
end
for _,cause in ipairs({"third party","target lost","wounded","winner"}) do
    test_hunt("cairn","ulu_hunter",cause)
    test_hunt("zoo","ulu_tamer",cause)
end

-- The fourth batch uses real slot IDs from the packed script and the same
-- duplicated callbacks as the older stories, including the campaign turn guard.
do
local function four(t)
    prepare(t)
    t.is_contained_in_region_group=no
    local f=t.owner
    f.is_dead=no
    t.rats,t.pool=0,{}
    function f:trade_value()return 115 end
    local old=cm.get_corruption_value_in_region
    function cm:get_corruption_value_in_region(a,k)
        return k:match("skaven") and a.rats or old(self,a,k)
    end
    function cm:get_total_corruption_value_in_region(a)return a.rats+a.vamp end
    function cm:change_corruption_in_province_by(_,k,n)
        local field=k:match("skaven") and "rats" or "vamp"
        t[field]=math.max(0,math.min(100,t[field]+n))
    end
    function f:mercenary_pool()return {mercenary_pool_units=function()return list(t.pool) end} end
    function cm:add_unit_to_faction_mercenary_pool(_,k,_,n)
        t.pool[#t.pool+1]={unit_record=function()return {key=function()return k end} end,n=n}
    end
    function cm:apply_custom_effect_bundle_to_faction(b) t.rights=b end
    function cm:set_mercenary_pool_unit_scripted_capacity_bonus(a,n) a.cap=n end
    function cm:add_units_to_faction_mercenary_pool(_,k,n)
        for _,u in ipairs(t.pool) do if u:unit_record():key()==k then u.n=u.n+n end end
    end
    local pb=cm.pending_battle()
    pb.attacker_won=yes
    function cm:pending_battle()return pb end
    cm.pending_battle_cache_num_attackers=function()return 1 end
    cm.pending_battle_cache_get_attacker=function()return 42,1,"test" end
    cm.pending_battle_cache_get_attacker_units=function()return t.units or {} end
    t.battle=pb
end
local history={prophet="sack",tank="steam",field="dead",maw="ogres",market="slavers"}
for _,k in ipairs({"bell","prophet","nest","tank","ice","range","saint","field","maw","market"}) do
    r=setup() four(r)
    local a=register(k)
    turn,roll=a.valid_from_turn-1,true
    if history[k] then
        battle()
        values.ulu_batch_one.history={[history[k]]={town1=turn-8}}
    elseif k=="bell" then r.is_province_capital=yes r.rats=10
    elseif k=="nest" then r.climate="climate_mountain"
    elseif k=="ice" then r.climate="climate_frozen"
    elseif k=="range" then r.owner.subculture=culture("wh_main_sc_grn_greenskins")
    elseif k=="saint" then r.inn="wh_main_emp_worship_1" end
    assert(not a:is_valid(),k)
    turn=turn+1
    assert(a:is_valid()==r.key and cases[#cases]==a.chance_if_valid,k)
    assert(not a:is_valid({town1="taken"}))
    if k=="market" then
        local race=r.owner.subculture
        for _,key in ipairs({"wh2_main_sc_def_dark_elves","wh3_dlc23_sc_chd_chaos_dwarfs"}) do
            r.owner.subculture=culture(key) assert(not a:is_valid())
        end
        r.owner.subculture=race
    end
    if history[k] then turn=turn+1
    elseif k=="bell" then r.rats=9
    elseif k=="range" then r.is_province_capital=yes
    elseif k=="saint" then r.inn=nil
    else r.climate="climate_temperate" end
    assert(not a:is_valid(),k)
    if k=="prophet" then
        assert(a.valid_from_turn==5 and a.chance_if_valid==8)
        r.co=-25 assert(not a:is_valid())
        r.co=-26
        for _,race in ipairs({"wh_main_sc_emp_empire","wh_main_sc_brt_bretonnia","wh3_main_sc_ksl_kislev"}) do
            r.owner.subculture=culture(race)
            assert(a:is_valid()==r.key)
        end
        r.owner.subculture=culture("wh_main_sc_dwf_dwarfs")
        assert(not a:is_valid())
        check("the Prophet visits the three eligible cultures below -25 or within ten turns of a sack",true)
    end
    check(k.." first turn, occupied settlement, chance and eligibility boundary",true)
end

local function tower(t)
    four(t)
    t.rats=77
    cm.random_number=function()return 2 end
    function t:garrison_residence() return {is_under_siege=function()return t.besieged end} end
    cm.find_valid_spawn_location_for_character_from_settlement=function()return -1,-1 end
    local orig=cm.get_faction
    cm.get_faction=function(self,key)
        if key:match("skv_skaven_qb") then return {is_dead=yes,is_null_interface=no,name=function()return key end,
            military_force_list=function() return list({}) end} end
        return orig(self,key)
    end
end
r=place("bell",tower) roll=true
local z=site(1)
z.count=9
next_turn()
check("tenth toll interrupts the first of three attempts",z.count==10 and r.rats==95 and gold==20000+13*77
    and z.phase=="bell195" and z.pending=="ulu_strokes" and #dialogs==1)
restore_sites()
assert(#dialogs==1 and gold==20000+13*77 and r.rats==95)
choose(1)
restore_sites()
check("let it ring preserves the price and waits until next turn",z.ringing and z.count==10 and #dialogs==1
    and not z.pending and z.phase=="bell195")
cm.random_number=function()return 1 end
r.rats=98
next_turn()
check("two tolls stop below 100",z.count==12 and r.rats==95 and z.phase=="bell215")
r.rats=100
next_turn()
check("falling corruption preserves the tolls and lowers the actual price",z.count==12 and r.rats==87 and z.phase=="bell207")
cm.random_number=function()return 2 end
r.rats=86 next_turn()
assert(z.count==12 and r.rats==99)
r.rats=87 next_turn()
check("twelve and 99 waits, twelve and 100 triggers the thirteenth",z.count==13 and site(1)==z and z.phase=="breach"
    and not r.slot and MINOR_CULT_REGIONS.town1 and not r.bundles.ulu_chimes)
do
    local paid=gold
    restore_sites()
    next_turn()
    check("blocked attack preserves ownership, no further income",site(1)==z and z.failures==2 and gold==paid)
    next_turn() next_turn()
    assert(not site(1) and gold==paid and not MINOR_CULT_REGIONS.town1)
    r=place("bell",tower) roll=true
    z=site(1)
    z.count,z.ringing,r.rats=10,true,77
    local chances={}
    function cm:random_percent(chance)
        chances[#chances+1]=chance
        return #chances>1
    end
    next_turn()
    check("last available attempt reaches 100 without a free thirteenth toll",z.count==12 and r.rats==100
        and table.concat(chances,",")=="90,90,95")
    r=place("bell",tower) roll=true
    z=site(1)
    z.count,z.ringing,r.rats=10,true,77
    next_turn()
    assert(z.count==13)
    for n=10,12 do
        r=place("bell",tower) roll=true gold=0
        z=site(1)
        z.count=n
        restore_sites() restore_sites()
        assert(z.pending=="ulu_strokes" and #dialogs==1 and gold==0 and r.rats==77 and z.count==n)
        local health={100,100,18,70}
        function r:slot_list()
            local a={}
            for i,kind in ipairs({"primary","secondary","secondary","port"}) do
                a[i]={type=function()return kind end,has_building=yes,building=function()return {
                    name=function()return i end,percent_health=function()return health[i]end} end}
            end
            return list(a)
        end
        function cm:instant_set_building_health_percent(key,i,v)assert(key==r:name())health[i]=v end
        choose(0) restore_sites() next_turn()
        assert(gold==0 and not site(1) and not MINOR_CULT_REGIONS.town1 and not r.slot)
        assert(table.concat(health,",")=="100,50,1,20")
    end
    check("legacy towers at ten to twelve offer one free, repairable demolition",true)
end
r=place("bell",tower) roll=true next_turn()
assert(site(1).count==3 and r.rats==100)
r.rats=11 cm.random_number=function()return 1 end next_turn()
check("zero silences the Bell and retires the type",not site(1) and not r.slot and register("bell").saved_data.status~=0)
-- Keep unrelated battles and the three shared quest factions out of the Bell's result.
do
    local function encounter(result)
        local t=place("bell",tower)
        local s=site(1)
        local host="wh2_main_skv_skaven_qb2"
        local ai=cm:get_faction(host)
        function ai:subculture() return "wh2_main_sc_skv_skaven" end
        local c={faction=function()return ai end,is_null_interface=no,has_military_force=yes,is_besieging=no,
                 military_force=function()return {command_queue_index=function()return 91 end} end}
        local orders,breaches,creates,kills=0,0,0,0
        local old=cm.get_faction
        function cm:get_faction(k)return k==host and ai or old(self,k)end
        ai.at_war_with=yes
        cm.cai_disable_movement_for_character,cm.enable_movement_for_character,cm.replenish_action_points=noop,noop,noop
        function cm:find_valid_spawn_location_for_character_from_settlement(k)assert(k==host)return 40,50 end
        function cm:create_force_with_general(k,units,key,x,y,kind,sub,_,_,_,_,_,cb)
            assert(k==host and key==t:name() and sub=="wh2_main_skv_grey_seer_ruin")
            local _,commas=units:gsub(",","")
            assert(commas==11)
            creates=creates+1
            cb(92)
        end
        function cm:get_character_by_cqi(id)if id==92 then return c end end
        function cm:kill_character(l)assert(c==l)kills=kills+1 end
        function cm:set_settlement_wall_health(city,n)assert(n==2)breaches=breaches+1 end
        function cm:attack_region(l,key,now)assert(l==c and key==t:name() and now)orders=orders+1 end
        function t:settlement()return {is_walled_settlement=yes,number_of_wall_breaches=function()return 0 end}end
        local ctx={faction=function()return ai end}
        values.ulu_batch_one.raids={wh2_main_skv_skaven_qb1={target="town2"}}
        s.count,t.besieged=13,true
        restore_sites()
        assert(s.phase=="breach" and not s.raid and not t.slot and MINOR_CULT_REGIONS.town1=="mc_ulu_bell_defence")
        reconcile_sites()
        restore_sites()
        assert(site(1)==s and register("bell").saved_data.status==1)
        t.besieged=false
        next_turn()
        assert(s.raid and s.raid.force==91 and creates==1)
        reconcile_sites()
        restore_sites()
        assert(site(1)==s and s.raid.host==host and creates==1)
        bells.bell_attack(ctx) bells.bell_attack(ctx)
        assert(orders==1 and breaches==1)
        if result=="lost" then
            c.is_null_interface=yes
            next_turn()
            assert(not site(1) and not t.slot and not MINOR_CULT_REGIONS.town1 and kills==0)
            return
        end
        if result=="capture" then
            t.owner=ai
            restore_sites()
            assert(not site(1) and kills==1)
            return
        end
        local pb=t.battle
        pb.siege_battle=no
        pb.battle_type=function()return "land_normal" end
        pb.attacker_won=result=="win" and no or yes
        pb.defender_won=result=="win" and yes or no
        local lead=999
        function cm:pending_battle_cache_get_attacker()return lead,91,host end
        bells.bell_pending(pb) bells.bell_completed(pb)
        assert(site(1)==s and s.phase=="breach")
        lead=92
        pb.has_contested_garrison=no
        bells.bell_pending(pb) bells.bell_completed(pb)
        assert(site(1)==s and s.phase=="breach")
        pb.has_contested_garrison=yes
        local target=world[2]
        pb.region_data=function()return {region=function()return target end}end
        bells.bell_pending(pb) bells.bell_completed(pb)
        assert(site(1)==s and s.phase=="breach")
        target=t
        local transfers,below,original=0,0,t.owner
        function t:foreign_slot_managers()
            return list({{faction=function()return {subculture=function()return "wh2_main_sc_skv_skaven"end,
                command_queue_index=function()return 43 end}end},{faction=function()return original end}})
        end
        local remove=cm.remove_faction_foreign_slots_from_region
        function cm:remove_faction_foreign_slots_from_region(id,key)
            if id==43 then below=below+1 else remove(self,id,key) end
        end
        function cm:transfer_region_to_faction(key,name)
            assert(name==host and key==t:name()) t.owner=ai transfers=transfers+1
        end
        bells.bell_pending(pb)
        if result=="early" then
            t.owner=ai
            restore_sites()
            assert(not site(1) and kills==0)
        end
        bells.bell_completed(pb) bells.bell_completed(pb)
        if result~="win" then
            assert(not site(1) and not t.slot and t.owner==ai and below==1 and kills==0)
            assert(transfers==(result=="early" and 0 or 1))
            return
        end
        assert(s.phase=="cracked" and t.level=="ulu_cracked_1" and kills==1 and below==0)
        assert(t.bundles.ulu_shard.wh3_main_effect_winds_of_magic_pool_cap==13 and not t.bundles.ulu_chimes)
        local paid=gold
        t.rats=0
        reconcile_sites()
        restore_sites()
        next_turn()
        assert(site(1)==s and s.phase=="cracked" and gold==paid)
        function cm:pending_battle_cache_num_defenders()return 2 end
        function cm:pending_battle_cache_get_defender(n)return n,n,"test" end
        function cm:get_military_force_by_cqi(n)return forces[n]end
        forces[1].is_null_interface=no
        forces[2]={bundles={},is_null_interface=no}
        for i=1,2 do
            bells.bell_pending(pb)
            assert(forces[1].bundles.ulu_cracked.ulu_thirteenth_charge==1 and not forces[2].bundles.ulu_cracked)
            bells.bell_completed(pb)
            assert(not forces[1].bundles.ulu_cracked)
        end
        target=world[2]
        bells.bell_pending(pb)
        assert(not forces[1].bundles.ulu_cracked)
        pb.has_contested_garrison=no
        target=t
        bells.bell_pending(pb)
        assert(not forces[1].bundles.ulu_cracked)
    end
    for _,mode in ipairs({"lost","capture","early","loss","win"})do encounter(mode)end
    check("Bell siege, Burrow conflict, reload, battlefield identity, both results and one shared charge",true)
end

r=place("prophet",four)
for _,v in ipairs({{-50,"frenzy"},{-49,"zeal"},{-25,"zeal"},{-24,"penitents"},{-1,"penitents"},{0,"prophet"},{99,"prophet"}}) do
    r.co=v[1] next_turn() assert(site(1).phase==v[2] and #dialogs==0)
    assert(r.level=="ulu_"..v[2].."_1")
    assert(r:has_effect_bundle("ulu_congregation")==(r.co<0))
end
r.co,r.rats=100,1 next_turn() assert(#dialogs==0)
r.rats=0 next_turn() assert(#dialogs==1) choose(0)
check("congregation thresholds, zero corruption, safe departure",not site(1))
do
    r=place("prophet",four)
    local source, original, count = r.slot, cm.foreign_slot_instantly_upgrade_building, 0
    function cm:foreign_slot_instantly_upgrade_building(slot,level)
        count=count+1
        original(self,slot,level)
    end
    local lookup=cm.get_faction
    function cm:get_faction(key)
        if key:match("^wh_main_chs_chaos_qb") then return {is_null_interface=no,is_dead=no} end
        return lookup(self,key)
    end
    r.co=100
    local s=site(1)
    s.request="doom"
    restore_sites() restore_sites()
    assert(#dialogs==1 and dialogs[1]=="ulu_doom" and count==1)
    choose(1)
    assert(s.must_spawn and not s.deployed and r.level=="ulu_last_stand_1")
    assert(r.bundles.ulu_congregation.wh_main_effect_attribute_enable_unbreakable==1)
    restore_sites() next_turn()
    assert(#dialogs==1 and s.must_spawn and count==2)
    check("the Prophet commits the full garrison before a spawn position is available",true)
    s.must_spawn,s.deployed,s.invader=nil,true,"foe"
    for _,n in ipairs({-1,-50,0,100}) do
        r.co=n
        bells.sync(s,r) restore_sites()
        assert(r.level==(n<0 and "ulu_last_stand_unrest_1" or "ulu_last_stand_1"))
        assert(s.deployed and s.invader=="foe" and r.slot==source and #dialogs==1)
        assert(r.bundles.ulu_congregation.wh_main_effect_attribute_enable_unbreakable==1)
    end
    check("the same slot and eight defenders survive changes of Control and repeated loads",count==4)
    assert(bells.victory("prophet",{region="town1",owner="test"},42))
    restore_sites() next_turn()
    check("staging the Shrine ends the temporary bonus and keeps a single reward",
        site(1).phase=="order" and not s.deployed and not s.invader and not r.bundles.ulu_congregation
        and #dialogs==1 and count==5 and r.level=="ulu_order_1")
    cm:remove_faction_foreign_slots_from_region(8,1)
    check("UI demolition refreshes income, removes the garrison and frees the slot",
          not site(1) and not r.slot and not r.bundles.ulu_congregation and count==6)
end
for i=0,1 do
    r=place("nest",four)
    battle() assert(site(1).phase=="chick")
    battle() assert(site(1).phase=="pair" and #dialogs==0)
    battle() choose(i) battle()
    check("three victories and two garrison Wyverns, choice "..i,site(1).phase==(i==0 and "eyrie" or "roosted")
        and #dialogs==1 and #r.pool==i and site(1).count==3)
end
local function team(key,art)
    local u=row(key)
    u.unit_category=culture(key) u.uses_hitpoints_in_campaign=no
    u.is_unit_in_set=function(_,k)return art and k=="all_land_artillery" end
    return u
end
for i=0,1 do
    r=place("tank",four)
    team("cavalry") finish() assert(not site(1).request)
    team("chariot") finish() assert(site(1).request=="horses")
    next_turn() choose(i)
    check("mixed team, towing and blockhouse "..i,i==0 and not site(1) and #r.pool==1 or
        i==1 and site(1).phase=="blockhouse" and #r.pool==0)
end
for _,norse in ipairs({false,true}) do
    r=place("ice",four)
    if norse then r.owner.subculture=culture("wh_dlc08_sc_nor_norsca") end
    next_turn()
    battle() assert(site(1).phase=="ice" and gold==20200)
    r.battle.attacker_won,r.battle.defender_won=no,yes
    r.units={{unit_key="wh_main_emp_art_mortar"}}
    battle() next_turn()
    check("ice breaks on an artillery defeat, Soulcrusher eligibility "..tostring(norse),
        gold==20200 and site(1).phase=="thaw" and #r.pool==(norse and 1 or 0))
end
for i=0,1 do
    r=place("range",four)
    local gun=team("artillery",true)
    finish() assert(not site(1).request)
    emit("EndOfRound")
    assert(math.abs(gun.hp-98)<0.001)
    lord.in_settlement=yes finish() next_turn() choose(i)
    lord.in_settlement=no finish() emit("EndOfRound")
    check("shelter, artillery and the doubled damage floor "..i,
        math.abs(gun.hp-(i==1 and 94 or 98))<0.001 and (i==0 and not site(1) or site(1).phase=="waaagh"))
end
for i,branch in ipairs({"sigmar","lady","ulric","ursun"}) do
    r=place("saint",four) r.inn="wh_main_emp_worship_1"
    local guest={has_region=yes,is_null_interface=no,region=lord.region,faction=function()return r.foe end}
    r.foe.is_human=no
    local function enter(c)emit("CharacterFinishedMovingEvent",{character=function()return c end})end
    enter(lord) enter(guest) assert(#dialogs==0)
    r.foe.subculture=culture("wh_main_sc_brt_bretonnia")
    enter(guest) choose(i-1) enter(guest)
    assert(#dialogs==1 and site(1).phase==branch)
    next_turn() assert(gold==20200)
    r.inn=nil emit("BuildingDemolished")
    next_turn()
    check("one "..branch.." dedication, benefits cease when the temple goes",gold==20200 and not site(1))
end
r=setup() four(r)
local function bloody(n,pct)
    local b=r.battle
    b.percentage_of_attacker_killed=function()return pct end
    b.percentage_of_defender_killed=b.percentage_of_attacker_killed
    b.attacker_casulaties=function()return pct*1000 end
    b.defender_casulaties=b.attacker_casulaties
    r.units={}
    for i=1,n do r.units[i]={unit_key="wh_main_emp_inf_swordsmen"} end
    battle()
    return register("field").condition(r)
end
assert(not bloody(29,1) and not bloody(30,0.499))
check("thirty units and half of the combatants killed",bloody(30,0.5))
r=place("field",four) r.owner.subculture=culture("wh_main_sc_vmp_vampire_counts")
for i=1,4 do next_turn() assert(site(1).count==i and site(1).phase=="field"..i) end
next_turn() next_turn()
check("the graveyard grants one Necromancer and one Claw",site(1).phase=="barrow" and #r.pool==1 and grants.wh_main_vmp_necromancer==1)
r=place("maw",four)
local a,b=team("a"),team("b")
a.hp,b.hp=50,0
next_turn() assert(site(1).count==2)
r.inn="wh_main_emp_farm_basic_1"
next_turn() assert(site(1).phase=="feast" and site(1).count==5 and #r.pool==0)
next_turn() assert(#r.pool==1 and site(1).count==8)
next_turn() next_turn()
assert(site(1).count==2 and site(1).fed and a.hp==60 and b.hp==0)
for j=1,4 do next_turn() end
check("Maw overflow, two feasts, no resurrection and a single reward",site(1).count==2 and a.hp==70 and b.hp==0 and #r.pool==1)
for i=0,1 do
    r=place("market",four) site(1).found=true
    finish() next_turn() choose(i)
    next_turn() assert(gold==20012)
    if i==0 then assert(site(1).phase=="quarter" and not traits.ulu_convoy)
    else assert(not site(1) and traits.ulu_convoy==1 and r.pool[1].n==3) end
    check("market visitor choice "..i,true)
end
local function challenger(t,race)
    local lookup=cm.get_faction
    t.foe.subculture=culture(race)
    cm.get_faction=function(self,k) if k=="foe" then return t.foe end return lookup(self,k) end
    cm.pending_battle_cache_num_defenders=function()return 1 end
    cm.pending_battle_cache_get_defender=function()return 100,55,"foe" end
    cm.pending_battle_cache_get_defender_units=function()return {} end
end
for _,k in ipairs({"prophet","field"}) do
    for _,win in ipairs({false,true}) do
        r=place(k=="prophet" and k or "tank",four)
        challenger(r,"wh_main_sc_vmp_vampire_counts")
        local d=values.ulu_batch_one
        d.hunts={[k]={owner="test",host="foe",force=55,region="town1"}}
        if not win then cm.pending_battle_cache_get_attacker_units=nil cm.pending_battle_cache_get_attacker=function()return 12,91,"other" end end
        r.vamp=95
        battle()
        assert(not d.hunts[k])
        if k=="prophet" then
            assert(win and site(1).phase=="order" or not win and not site(1))
        else
            assert(site(1).phase=="tank" and (traits.ulu_pyre==1)==win and r.vamp==(win and 35 or 95))
        end
        check(k.." hunt, owner destroyed the target "..tostring(win),true)
    end
end

for _,race in ipairs({"wh3_dlc23_sc_chd_chaos_dwarfs","wh2_main_sc_def_dark_elves"}) do
    r=place("market",four)
    challenger(r,"wh_main_sc_emp_empire")
    battle() assert(#dialogs==0)
    r.foe.subculture=culture(race)
    battle() assert(#dialogs==1)
    choose(1)
    local movement=35
    function lord:action_points_remaining_percent()return movement end
    function cm:replenish_action_points(_,pct)movement=100*pct end
    battle() assert(movement==65)
    battle() assert(movement==65)
    next_turn() movement=92 battle()
    check("convoy once per turn, capped at full movement against "..race,movement==100)
end
-- CA can retire the foreign building before RegionFactionChangeEvent. Only
-- the named town and the original attacker can complete this order.
r=place("prophet",four)
local invader="foe"
site(1).invader=invader
local d=values.ulu_batch_one
d.raids={foe={host=invader,leader=45,force=19,enemy="test",target="town1",doom=true}}
local ordered,razed=0,0
local general={command_queue_index=function()return 45 end,faction=function()return r.foe end}
r.foe.at_war_with=yes
function cm:get_military_force_by_cqi(id)
    assert(id==19)
    return {is_null_interface=no,has_general=yes,general_character=function()return general end}
end
cm.cai_disable_movement_for_character=noop
cm.enable_movement_for_character=noop
cm.replenish_action_points=noop
function cm:attack_region(c,k)assert(c==general and k=="town1") ordered=ordered+1 end
function cm:set_region_abandoned(k)assert(k=="town1") razed=razed+1 r.ruin=true end
r.foe.is_human=no
local phase={faction=function()return r.foe end}
emit("FactionBeginTurnPhaseNormal",phase)
emit("FactionBeginTurnPhaseNormal",phase)
assert(ordered==1)
d.sites.town1=nil
r.owner=r.foe
emit("RegionFactionChangeEvent",{region=function()return r end})
emit("RegionFactionChangeEvent",{region=function()return r end})
check("assault the prophesied town once per turn and raze it after slot removal",razed==1 and not d.raids.foe)

-- Batch 5. Drive the packaged callbacks from the same controlled campaign.
local function five(t)
    four(t)
    lord.is_wounded=no
    spy.command_queue_index=function()return 43 end
    cm.get_character_by_cqi=function(_,id) return id==42 and lord or id==43 and spy end
    cm.add_agent_experience=function(_,c,n,rank) c.credit=(c.credit or 0)+n end
    t.infections=0
    cm.faction_add_pooled_resource=function(_,f,k,why,n)t.infections=t.infections+n end
    cm.add_development_points_to_region=function(_,k,n)t.surplus=(t.surplus or 0)+n end
    for i=1,3 do
        local a=world[i]
        a.rats=0
        a.foreign_slot_managers=function()return list(a.managers or {}) end
        local settlement=a:settlement()
        settlement.logical_position_x=function()return i end
        settlement.logical_position_y=function()return 1 end
        a.settlement=function()return settlement end
    end
    t.adjacent_region_list=function()return list({world[2],world[3]}) end
    local prior=cm.get_corruption_value_in_region
    function cm:get_corruption_value_in_region(r,key)
        if key=="wh3_main_corruption_nurgle" then return r.fever or 0 end
        return prior(self,r,key)
    end
    local alter=cm.change_corruption_in_province_by
    function cm:change_corruption_in_province_by(p,k,n)
        if k=="wh3_main_corruption_nurgle" then t.fever=math.max(0,(t.fever or 0)+n)
        else alter(self,p,k,n) end
    end
end
local function ruins(sc,when)
    local d=values.ulu_batch_one
    d.losses={town2={race=sc,turn=when},town3={race="other",turn=when}}
end
local windows={pilgrims="relic",cauldron="fever",pit="orc",residence="murder",burrow="collapse",warshrine="altar"}
for _,key in ipairs({"pilgrims","cauldron","pit","residence","burrow","refugees","warshrine"}) do
    r=setup() five(r)
    local t=register(key)
    turn,roll=t.valid_from_turn-1,true
    battle()
    assert(not t:is_valid())
    if windows[key] then values.ulu_batch_one.history={[windows[key]]={town1=turn-8}}
    else ruins("unknown",turn-8) end
    assert(not t:is_valid())
    turn=turn+1
    assert(t:is_valid()=="town1" and cases[#cases]==t.chance_if_valid,key)
    assert(not t:is_valid({town1="occupied"}))
    local wrong=({pilgrims="wh_main_sc_grn_greenskins",pit="wh_main_sc_grn_greenskins",residence="wh2_main_sc_skv_skaven",
        burrow="wh2_main_sc_skv_skaven",refugees="wh2_main_sc_def_dark_elves"})[key]
    if wrong then local race=r.owner.subculture r.owner.subculture=culture(wrong) assert(not t:is_valid()) r.owner.subculture=race end
    if key=="refugees" then
        world[2].ruin=false assert(not t:is_valid()) world[2].ruin=true
    end
    turn=turn+1
    check(key.." opens once at age nine, excludes invalid owners and expires at ten",not t:is_valid())
end

r=place("pilgrims",five)
row("wh_main_brt_cav_grail_knights")
finish() assert(site(1).phase=="pilgrims")
next_turn() finish() finish()
assert(site(1).phase=="chapel" and gold==19900 and #dialogs==0)
r.owner.subculture=culture("wh_main_sc_brt_bretonnia")
next_turn()
check("fixed pilgrim camp, later visit and Bretonnian chapel",gold==19800 and r.infections==2)
for i=0,1 do
    r=place("cauldron",function(a)five(a) a.fever=49 end)
    assert(#dialogs==0)
    r.fever=50 next_turn() choose(i)
    assert(site(1).phase==(i==0 and "hospital" or "strain") and r.fever==(i==0 and 0 or 50))
    r.owner.subculture=culture("wh3_main_sc_nur_nurgle")
    next_turn()
    check("Cauldron threshold and Infections, choice "..i,r.infections==(i==0 and 0 or 200) and #dialogs==1)
end
r=place("cauldron",function(a)five(a) a.fever=53 end)
check("Cauldron on discovery",dialogs[1]=="ulu_ladle")
local function trained(caste,source,base)
    local u=row("test_foot")
    u.rank=base or 0
    u.military_force=lord.military_force
    u.has_force_commander=yes
    u.force_commander=function()return lord end
    u.faction=lord.faction
    u.unit_caste=culture(caste)
    u.recruitment_source_key=culture(source)
    local ctx={unit=function()return u end}
    emit("UnitTrained",ctx) emit("UnitTrained",ctx)
    return u
end
r=place("pit",five)
for _,source in ipairs({"faction_recruitment","mercenary_recruitment",""}) do
    assert(trained("melee_infantry",source).rank==0)
end
assert(trained("missile_infantry","province_recruitment").rank==0)
for n=1,6 do
    local u=trained("melee_infantry","province_recruitment")
    assert(u.rank==(n%3==0 and 5 or 2) and not u.frenzy)
    assert(site(1).count==n%3 and #r.pool==(n<3 and 0 or 1))
end
check("two champions, six completions, one regiment and no extra income",r.pool[1].n==1 and gold==20000)
check("pit honours other rank bonuses and caps at nine",trained("melee_infantry","province_recruitment",8).rank==9
    and trained("melee_infantry","province_recruitment",2).rank==4
    and trained("melee_infantry","province_recruitment",9).rank==9 and r.pool[1].n==1)
for i=0,1 do
    r=place("residence",function(t)five(t) if i==0 then t.rats=75 end end)
    assert(site(1).taint=="skaven")
    spy.is_embedded_in_military_force=yes
    finish() assert(not site(1).request)
    spy.is_embedded_in_military_force=no
    finish() finish() next_turn() choose(i)
    assert(spy.credit==4000)
    if i==0 then
        assert(site(1).phase=="chapter" and r.rats==25 and grants.wh_main_emp_witch_hunter==1)
        assert(r.bundles.ulu_cases.wh3_main_effect_corruption_skaven_buildings==-8)
    else
        assert(not site(1) and traits.ulu_inquisitor==1 and not r.bundles.ulu_cases)
        r.rats=88
        local cast={character=function()return spy end,ability=culture("assault"),
            garrison_residence=function()return {is_null_interface=no,region=function()return r end,faction=function()return r.foe end} end,
            mission_result_success=no,mission_result_critial_success=no}
        emit("CharacterGarrisonTargetAction",cast) assert(r.rats==88)
        cast.mission_result_success=yes
        emit("CharacterGarrisonTargetAction",cast) assert(r.rats==58)
    end
    check("one Witch Hunter investigation, choice "..i,#dialogs==1)
end
for _,first in ipairs({1,2}) do
    local temple=place("manann",function(t)
        local port_slot=t:settlement().port_slot
        five(t)
        t:settlement().port_slot=port_slot
    end)
    local burrow=register("burrow")
    world[2].ruin=false
    cm:add_foreign_slot_set_to_region_for_faction(8,2,burrow.slot_key)
    MINOR_CULT_REGIONS.town2=burrow.key
    burrow.saved_data.status,burrow.saved_data.region_key=1,"town2"
    burrow:creation_event("town2",turn)
    next_turn()
    local army=forces[1].bundles
    local region=world[2].bundles
    local movement="wh_main_effect_force_all_campaign_movement_range"
    assert(army.ulu_temple_road[movement]==30 and not army.ulu_passage)
    assert(region.ulu_passage[movement]==40 and region.ulu_passage.wh_main_effect_force_army_campaign_ambush_defence_success_chance==-40)
    local progress=temple.rats
    cm:remove_faction_foreign_slots_from_region(8,first)
    restore_sites()
    assert(temple.rats==progress and not site(first) and site(3-first))
    assert((army.ulu_temple_road~=nil)==(first==2) and (region.ulu_passage~=nil)==(first==1))
    cm:remove_faction_foreign_slots_from_region(8,3-first)
    restore_sites()
    check("Manann and the Burrow survive independent removal and reload, first slot "..first,
          not army.ulu_temple_road and not region.ulu_passage)
end
r=place("burrow",function(t) five(t) t.rats=39 end)
assert(r.rats==69)
local sk={name=culture("skaven"),subculture=culture("wh2_main_sc_skv_skaven")}
local removal={owner=function()return sk end,reason=culture("paid_removal"),
    slot_set_key=culture("wh2_dlc12_slot_set_underempire"),region=function()return world[2] end}
world[2].ruin=false
emit("ForeignSlotManagerRemovedEvent",removal)
emit("ForeignSlotManagerRemovedEvent",removal)
assert(r.rats==99 and not site(1).must_spawn)
r.rats=100
local old=cm.get_faction
function cm:get_faction(k)
    if k:match("skv_skaven_qb") then return {is_dead=no,is_null_interface=no} end
    return old(self,k)
end
next_turn()
check("Burrow counts original and distant collapse once each, waits on a failed spawn",site(1).must_spawn)
for _,win in ipairs({true,false}) do
    r=place("tank",five)
    challenger(r,"wh2_main_sc_skv_skaven")
    values.ulu_batch_one.hunts={burrow={owner="test",host="foe",force=55,region="town1"}}
    if not win then cm.pending_battle_cache_get_attacker_units=nil cm.pending_battle_cache_get_attacker=function()return 12,91,"other" end end
    battle()
    check("Burrow hunt after slot reuse, owner victory "..tostring(win),not values.ulu_batch_one.hunts.burrow and
        (traits.ulu_tunnel==1)==win and site(1).phase=="tank")
end
do
    r=place("refugees",function(t)five(t) battle() ruins("wh_dlc05_sc_wef_wood_elves",turn) t.surplus=2 end)
    emit("FactionTurnEnd",{faction=function()return r.owner end})
    r.tier=3
    for _=1,3 do emit("BuildingCompleted",{building=function()return {region=function()return r end} end}) end
    assert(site(1).request=="refugees_wef" and not site(1).pending and #dialogs==0)
    next_turn()
    assert(site(1).pending=="ulu_refugees_wef" and #dialogs==1)
    choose(0)
    next_turn()
    check("a settlement upgrade between turns queues only one Wood Elf charter decision",
        #dialogs==1 and #r.pool==1 and r.surplus==4 and not site(1))
end
for k,race in pairs({emp="wh_main_sc_emp_empire",brt="wh_main_sc_brt_bretonnia",ksl="wh3_main_sc_ksl_kislev",
    cth="wh3_main_sc_cth_cathay",dwf="wh_main_sc_dwf_dwarfs",def="wh2_main_sc_def_dark_elves",hef="wh2_main_sc_hef_high_elves",
    wef="wh_dlc05_sc_wef_wood_elves",lzd="wh2_main_sc_lzd_lizardmen",fallback="other"}) do
    for i=0,1 do
        r=place("refugees",function(t)five(t) battle() ruins(race,turn) t.surplus=4 end)
        local label=k=="fallback" and "emp" or k
        assert(site(1).origin==label and #dialogs==0)
        next_turn() assert(gold==19850)
        if i==0 then
            world[2].ruin=false
            emit("RegionFactionChangeEvent",{region=function()return world[2] end,previous_faction=function()return r.foe end,reason=culture("resettled")})
        else
            r.tier=3 emit("BuildingCompleted",{building=function()return {region=function()return r end} end})
        end
        choose(i) next_turn()
        if i==0 then assert(not site(1) and r.surplus==5 and #r.pool==1)
        else assert(site(1).phase=="charter_"..label and #r.pool==0) end
        check(label.." refugees, frozen origin and housing payments end, choice "..i,#dialogs==1 and gold==19850)
    end
end
for i=0,1 do
    r=place("warshrine",five)
    challenger(r,"wh_main_sc_chs_chaos")
    local army={is_null_interface=no,is_armed_citizenry=no,command_queue_index=function()return 55 end}
    cm.get_military_force_by_cqi=function(_,id) if id==55 then return army end return forces[id] end
    r.foe.military_force_list=function()return list({army}) end
    battle() finish() assert(site(1).count==0 and not site(1).request)
    r.foe.military_force_list=function()return list({}) end
    for n=1,3 do battle() assert(site(1).count==n) end
    finish() next_turn() choose(i)
    check("Warshrine ignores surviving armies, three Favours and permanent choice "..i,
        #dialogs==1 and (i==0 and not site(1) and traits.ulu_shattered==1
            or i==1 and site(1).phase=="consecrated" and traits.ulu_answered==1))
end
do
    r=setup() five(r)
    challenger(r,"wh_main_sc_grn_greenskins")
    local function occupation(t,decision)
        emit("CharacterPerformsSettlementOccupationDecision",{
            occupation_decision_type=culture("occupation_decision_"..decision),previous_owner=culture("foe"),
            character=function()return lord end,
            garrison_residence=function()return {region=function()return t end} end})
    end
    local function transfer(t)
        emit("RegionFactionChangeEvent",{previous_faction=function()return r.foe end,
            region=function()return t end,reason=culture("abandoned")})
    end
    local pit=register("pit")
    occupation(r,"sack") assert(not pit.condition(r))
    occupation(r,"loot") transfer(r) assert(pit.condition(r))
    r.owner=r.foe transfer(r)
    check("only a Greenskin conquest by the current owner qualifies",not pit.condition(r))
    local refugee=register("refugees")
    transfer(world[2]) transfer(world[3]) assert(not refugee.condition(r))
    occupation(world[2],"raze_without_occupy") assert(not refugee.condition(r))
    occupation(world[3],"raze") transfer(world[3])
    check("two actual raze decisions qualify, two voluntary abandonments do not",refugee.condition(r))
end
do
    local native="attempt_to_spawn_scripted_army_for_region_owning_daemon_faction"
    local list={}
    for i=1,10 do list[i]={key=culture(i==2 and "province" or "other"..i)} end
    _G[native]=function(_,_,_,_,items)
        local count=0
        for _,p in ipairs(items) do if p:key()=="province" then count=count+1 end end
        return count.."/"..#items
    end
    r=place("cauldron",function(t) five(t) t.fever=80 end)
    local function draw(race) return _G[native](nil,nil,race or "wh3_main_sc_nur_nurgle",nil,list) end
    assert(draw()=="3/12" and draw()=="3/12" and #list==10)
    assert(draw("wh3_main_sc_kho_khorne")=="1/10")
    choose(0)
    check("only Nurgle draws 3/12, native list stays intact, hospital restores 1/10",draw()=="1/10")
    _G[native]=nil
end
do
    r=setup() five(r)
    local cauldron=register("cauldron")
    local plague={is_null_interface=no,plague_record=culture("wh2_main_plague_skaven"),
        creator_faction=function()return r.owner end}
    local ctx={target_region=function()return r end,plague=function()return plague end,is_removed=yes}
    emit("RegionInfectionEvent",ctx) assert(not cauldron.condition(r))
    plague.plague_record=culture("wh3_dlc25_nur_random_plague_1")
    ctx.is_removed=no emit("RegionInfectionEvent",ctx) assert(not cauldron.condition(r))
    ctx.is_removed=yes emit("RegionInfectionEvent",ctx)
    check("Cauldron requires the end of a Nurgle infection",cauldron.condition(r))
end
do
    r=setup() five(r)
    local shrine=register("warshrine")
    challenger(r,"wh_main_sc_chs_chaos")
    local faction="wh_main_emp_empire"
    cm.pending_battle_cache_get_defender=function()return 100,55,faction end
    cm.pending_battle_cache_get_defender_units=function()return {{unit_key="wh3_dlc20_chs_mon_warshrine_mkho"}} end
    local old=cm.get_faction
    cm.get_faction=function(self,k) if k==faction then return r.foe end return old(self,k) end
    battle() assert(not shrine.condition(r))
    faction="wh_main_chs_chaos" battle()
    check("a marked Warshrine qualifies only on the defeated Chaos side",shrine.condition(r))
end
do
    r=place("pilgrims",five)
    challenger(r,"wh_main_sc_grn_greenskins")
    cm.pending_battle_cache_get_attacker=function()return 100,55,"foe" end
    cm.pending_battle_cache_get_defender=function()return 42,1,"test" end
    r.battle.defender_won,r.battle.attacker_won=yes,no
    r.battle.has_contested_garrison=no
    battle() assert(site(1).phase=="pilgrims")
    r.battle.has_contested_garrison=yes
    battle() battle()
    check("a field victory leaves the camp, a successful settlement defence consecrates it once",
        site(1).phase=="chapel" and #dialogs==0)
end
do
    r=place("cauldron",five)
    local m=forces[1]
    local positive="wh3_dlc25_nur_random_plague_1_force_positive"
    local negative="wh3_dlc25_nur_random_plague_1_force_negative"
    m.get_plague_if_infected=function()return {is_null_interface=no} end
    m.bundles={[positive]=true,[negative]=true}
    m.effect_bundles=function()return list({{key=culture(positive)},{key=culture(negative)}})end
    emit("MilitaryForceInfectionEvent",{is_removed=no})
    check("protection removes only harmful symptoms",m.bundles[positive] and not m.bundles[negative])
end
do
    r=place("warshrine",five)
    challenger(r,"wh_main_sc_chs_chaos")
    local troops={}
    for id=55,57 do
        troops[id]={is_null_interface=no,is_armed_citizenry=no,command_queue_index=function()return id end}
    end
    cm.get_military_force_by_cqi=function(_,id)return troops[id] or forces[id] end
    cm.pending_battle_cache_num_defenders=function()return 3 end
    cm.pending_battle_cache_get_defender=function(_,i)return 99+i,54+i,"foe" end
    r.foe.military_force_list=function()return list({troops[56]}) end
    battle() assert(site(1).count==2)
    r.foe.military_force_list=function()return list({})end
    battle() assert(site(1).count==3)
    finish() next_turn() assert(site(1).pending=="ulu_voice")
    r.ruin=true
    emit("RegionFactionChangeEvent",{region=function()return r end})
    choose(1)
    check("separate field losses count to three and losing the site invalidates a pending voice",
        not site(1) and not traits.ulu_answered and not r.bundles.ulu_favours)
end
do
    r=place("refugees",function(t)five(t) battle() ruins("wh_main_sc_brt_bretonnia",turn) t.tier=3 t.surplus=5 end)
    assert(dialogs[1]=="ulu_refugees_brt")
    choose(0) next_turn()
    check("maximum tier offers the charter immediately and a full surplus stays capped",
        #dialogs==1 and r.surplus==5 and not site(1) and #r.pool==1 and gold==20000)
end
do
    r=setup() five(r)
    local victim={hero=true,is_null_interface=no,region=function()return r end,has_region=yes,faction=function()return r.foe end}
    local ctx={character=function()return spy end,target_character=function()return victim end,
        ability=culture("assassinate"),agent_action_key=culture("wh2_main_agent_action_champion_hinder_agent_assassinate"),
        mission_result_success=yes,mission_result_critial_success=no}
    local house=register("residence")
    emit("CharacterCharacterTargetAction",ctx) assert(not house.condition(r))
    ctx.mission_result_success,ctx.mission_result_critial_success=no,yes
    emit("CharacterCharacterTargetAction",ctx)
    check("a critical assassination qualifies, an ordinary wound does not",house.condition(r))
end
for choice=0,1 do
    r=place("residence",five)
    r.owner.at_war_with=function(_,fa)return fa==r.foe end
    local targets={lord,spy}
    for i=4,1,-1 do
        targets[#targets+1]={hero=true,is_null_interface=no,is_wounded=no,is_embedded_in_military_force=function()return i==1 end,
            logical_position_x=function()return i+1 end,logical_position_y=function()return 1 end,
            command_queue_index=function()return 50+i end,faction=function()return r.foe end}
    end
    r.characters_in_region=function()return list(targets) end
    local wounded={}
    cm.wound_character=function(_,x,n)assert(n==5) wounded[#wounded+1]=x:command_queue_index() end
    finish() next_turn() choose(choice)
    if choice==0 then next_turn() end
    check("Witch Hunter target order and five-turn wounds, choice "..choice,
        table.concat(wounded,",")==(choice==0 and "52" or "51,52,53"))
end

-- Batch 6. Drive the packed listeners twice where the engine can repeat a notification.
do
local function six(t)
    cm:get_faction("foe").is_dead=no
    prepare(t)
    t.foe.allied_with=no
    lord.is_besieging=no
    spy.command_queue_index=function()return 43 end
    spy.rank=function()return 10 end
    t.owner.faction_leader=function()return lord end
    t.owner.allied_with=no
    cm.get_character_by_cqi=function(_,id) if id==42 then return lord elseif id==43 then return spy end end
    cm.get_total_corruption_value_in_region=function(_,a)return a.vamp+a.tz end
    cm.force_add_ancillary=function(_,c,k) assert(c==lord) t.items=(t.items or 0)+1 end
    cm.random_number=function(_,hi,lo)return t.draw or lo or 1 end
    cm.add_agent_experience=function(_,c,n)assert(c==spy) t.xp=n end
    cm.change_character_custom_name=function(_,c,name)assert(c==spy and name=="Exalted Horror")end
    cm.create_agent=function(_,_,kind,key)
        assert(kind=="runesmith" and key=="wh3_main_tze_iridescent_horror_tzeentch")
        t.spawn=(t.spawn or 0)+1
        return spy
    end
    cm.apply_custom_effect_bundle_to_faction=function(_,b)t.study=b end
    cm.trigger_incident=noop
end
-- Batch seven. Drive the same compiled closures the pack registers and replace
-- only game interfaces. The standalone mod exports no testing API.
do
    local function prep(t)
        six(t)
        lord.is_wounded=no
        lord.has_military_force=yes
        lord.rank=function()return 8 end
        lord.family_member=function()return lord end
        t.pool={}
        function t.owner:mercenary_pool()return {mercenary_pool_units=function()return list(t.pool)end}end
        function cm:add_unit_to_faction_mercenary_pool(_,k,_,n)
            t.pool[#t.pool+1]={unit_record=function()return {key=function()return k end} end,n=n}
        end
        spy.family_member=function()return spy end
        cm.get_winds_of_magic_in_area_for_region=function()return t.winds or 1 end
        cm.force_winds_of_magic_change=function(_,_,strength)t.winds=tonumber(strength:sub(-1)) end
        cm.remove_effect_bundle_from_region=noop
        cm.add_experience_to_unit=function(_,u,n)u.rank=u.rank+n end
    end
    for _,k in ipairs({"footprint","pocket","derby","glass","strongbox","colours","sawbones","altar","ribs","chains"}) do
        r=place(k,prep)
        check(k.." created with the owner and province recorded",site(1).kind==k and site(1).province=="province")
    end
    -- Give individual patients independent traits, as the game does.
    local function patient(c)
        c.conditions={}
        function c:trait_points(k) return self.conditions[k] or 0 end
        c.trait_level=c.trait_points
        function c:is_wounded() return self.hurt or false end
        function cm:force_add_trait(who,key,_,n)
            who.conditions[key]=who:trait_points(key)+n
        end
    end
    for op=0,10 do
        r=place("sawbones",prep)
        patient(lord)
        r.owner.character_list=function() return list({lord}) end
        local rolls=0
        function cm:random_percent(p) assert(p==50) rolls=rolls+1 return op~=0 end
        function cm:random_number(n) assert(n==10) return op end
        seven.recover(r.owner)
        lord.hurt=true
        seven.recover(r.owner)
        seven.recover(r.owner)
        assert(rolls==0)
        lord.hurt=false
        seven.recover(r.owner)
        seven.recover(r.owner)
        local key="ulu_operation_"..op
        assert(rolls==1 and (op==0 and not next(lord.conditions) or lord.conditions[key]==1))
        if op~=0 then
            lord.hurt=true
            seven.recover(r.owner)
            lord.hurt=false
            seven.recover(r.owner)
            assert(rolls==1 and lord.conditions[key]==1)
        end
    end
    check("Sawbones tests one miss and every operation, with no reroll or second operation",true)
    for _,mode in ipairs({"embedded","solo","higher","tie"}) do
        r=place("pocket",prep)
        patient(lord)
        patient(spy)
        local present=true
        lord.is_caster=(mode=="higher" or mode=="tie") and yes or no
        spy.is_caster=yes
        spy.rank=function()return mode=="tie" and 8 or 10 end
        spy.has_military_force=mode=="solo" and no or yes
        spy.in_settlement=no
        lord.has_region=function()return present end
        spy.has_region=lord.has_region
        forces[1].character_list=function()return list({spy,lord})end
        r.owner.character_list=function()return list({lord,spy})end
        local visitor=mode=="solo" and spy or lord
        local expected=mode=="tie" and lord or spy
        local calls=0
        function cm:wound_character(c,n)
            assert(n==5 and c==expected)
            c.hurt=true
            calls=calls+1
        end
        seven.arrive(visitor)
        assert(calls==0 and site(1))
        present=false
        seven.arrive(visitor)
        present=true
        seven.arrive(visitor)
        seven.arrive(visitor)
        assert(calls==1 and not site(1) and expected.conditions.ulu_outside==1)
        expected.conditions.wh3_main_trait_wounded=1
        seven.recover(r.owner)
        assert(expected.conditions.wh3_main_trait_wounded==1)
        expected.hurt=false
        seven.recover(r.owner)
        seven.recover(r.owner)
        check("Pocket selects "..mode.." caster on entry and tops up the injury once",
            expected.conditions.wh3_main_trait_wounded==3 and not next(values.ulu_batch_one.outside))
    end
    for answer=0,1 do
        r=place("altar",prep)
        local altar=site(1)
        local owner=r.owner
        patient(lord)
        patient(spy)
        lord.inventory,spy.inventory={},{}
        function lord:has_ancillary(key) return self.inventory[key] end
        spy.has_ancillary=lord.has_ancillary
        function cm:force_remove_trait(c,key)c.conditions[key]=nil end
        function cm:force_add_ancillary(c,key) c.inventory[key]=true end
        function cm:force_remove_ancillary_from_faction(f,key)
            assert(f==owner)
            lord.inventory[key],spy.inventory[key]=nil,nil
        end
        seven.issue(altar,r,lord)
        assert(altar.issued and lord.conditions.ulu_seniority==1)
        for i=1,6 do
            values.ulu_batch_one.seven_battle={{owner=altar.owner,carrier=true}}
            seven.battle()
            seven.battle()
            assert(altar.count==i and lord.conditions.ulu_seniority==i+1)
            assert(#dialogs==(i==6 and 1 or 0))
        end
        if answer==1 then
            local spawned=0
            cm.find_valid_spawn_location_for_character_from_settlement=function()return -1,-1 end
            assert(not seven.promote(altar,r,1) and lord.inventory.ulu_mascot)
            cm.find_valid_spawn_location_for_character_from_settlement=function()return 10,20 end
            function cm:create_agent(_,kind,key)
                assert(kind=="champion" and key=="ulu_unslain_goat")
                spawned=spawned+1
                spy.character_subtype_key=function()return key end
                spy.rank=function()return 1 end
                return spy
            end
            function cm:add_agent_experience(c,n)assert(c==spy and n==6)end
            function cm:set_character_immortality(c,v)assert(c==spy and v)end
            function cm:change_character_custom_name(c,name)assert(c==spy and name=="The Unslain Goat")end
            choose(1)
            assert(spawned==1 and not site(1) and spy.inventory.ulu_goat_helmet)
            assert(spy.conditions.ulu_commission==1 and #r.pool==0)
            spy.rank=function()return 20 end
            owner.home_region=no
            seven.officer(owner)
            seven.officer(owner)
        else
            choose(0)
            assert(altar.phase=="goatshrine")
        end
        check("Six separate victories and answer "..answer.." use the Goat once and grant one bodyguard",
            not lord.inventory.ulu_mascot and not lord.conditions.ulu_seniority and #r.pool==1
            and r.pool[1]:unit_record():key()=="ulu_bst_inf_witnesses")
    end
    r=place("glass",prep)
    for _,key in ipairs({"wh_main_emp_inf_spearmen_0","wh_main_emp_inf_swordsmen","wh_main_emp_inf_spearmen_0",
                         "wh_main_emp_veh_steam_tank","ulu_emp_veh_last_tram","ulu_unslain_goat"}) do
        cm:grant_unit_to_character(lord,key)
    end
    local s=site(1)
    for i=1,10 do
        for n=1,2 do
            seven.reflect(s,r,lord,i)
            assert(#s.visible==3 and s.visible[1]=="wh_main_emp_veh_steam_tank")
            assert(s.count==math.min(10,i*3) and #s.reserve==math.min(19,math.max(0,i*3-10)))
            assert(not s.commander)
        end
    end
    seven.reflect(s,r,lord,11)
    check("Glass 10 plus 19 waits for a further visit and takes a rank snapshot",
          s.commander.rank==8 and s.commander.due==12 and #s.reserve==19)
    r=place("strongbox",prep)
    local a={a=3,b=1,c=2}
    check("Selected duplicates salvage once each",seven.confirm(a,{a=2,c=1},{a=1,b=1,c=1})==3)
    check("Cancellation, wrong items, extra losses and fusion are ignored",
        seven.confirm(a,{a=1},a)==0 and seven.confirm(a,{a=1},{a=3,c=2})==0
        and seven.confirm(a,{a=1},{a=2,c=2})==0 and seven.confirm(a,{a=2},{a=1,b=1,c=2,d=1})==0)
    s=site(1)
    seven.salvaged(s,r,4)
    assert(not r.items)
    seven.salvaged(s,r,15)
    check("Three rewards, one choice and four excess items",r.items==3 and #dialogs==1 and s.count==19)
    choose(1)
    check("Keeping the Strongbox spends three excess and carries one forward",s.phase=="feeding" and r.items==4)
    seven.salvaged(s,r,2)
    assert(r.items==5 and #dialogs==1)
    for choice=0,1 do
        r=place("derby",prep)
        s=site(1)
        for n=1,15 do
            seven.tick(s,r,s.started+n)
            assert(s.count==math.floor(n/5))
        end
        assert(r.hp==25 and #dialogs==1)
        choose(choice)
        seven.tick(s,r,s.started+20)
        check("Derby choice "..choice.." decides the fourth race",#dialogs==1 and
              ((choice==1 and s.phase=="circuit" and r.hp==25) or (choice==0 and s.phase=="racing" and r.hp==0)))
    end
    r=place("footprint",prep)
    s=site(1)
    seven.stamp(s,r,5)
    assert(r.hp==100 and s.phase=="footprint")
    seven.stamp(s,r,4)
    seven.stamp(s,r,1)
    check("Mutually exclusive Footprint outcomes only fire once",r.hp==50 and s.phase=="tracks")
    r=place("chains",prep)
    s=site(1)
    local regiment={hp=100,uses_hitpoints_in_campaign=yes,
        percentage_proportion_of_full_strength=function(u)return u.hp end}
    local force={unit_list=function()return list({regiment})end,command_queue_index=function()return 356 end}
    local visitor={military_force=function()return force end}
    r.winds=3
    seven.release(s,r,20)
    assert(s.phase=="chains" and regiment.hp==100)
    r.winds=4
    seven.release(s,r,21)
    assert(s.phase=="unchained")
    local is_general=cm.char_is_general_with_army
    cm.char_is_general_with_army=function(_,c)return c==visitor end
    r.characters_in_region=function()return list({visitor})end
    for turn=21,30 do
        r.winds=1
        seven.storms(turn)
        seven.storms(turn)
        assert(math.abs(regiment.hp-(100-5*(turn-20)))<.001 and r.winds==5)
        if turn==26 then values.ulu_batch_one.sites={} end
    end
    seven.storms(31)
    check("A ten-turn storm survives demolition, applies once a turn and stops on turn eleven",
        math.abs(regiment.hp-50)<.001 and r.winds==4)
    r.winds=1
    seven.storms(32)
    assert(r.winds==4)
    r.winds=5
    seven.storms(33)
    check("Released Winds floor allows stronger Winds",r.winds==5)
    cm.char_is_general_with_army=is_general

    r=place("glass",prep)
    local host={name=function()return "hunter" end,at_war_with=yes}
    local hunter={is_null_interface=no,has_military_force=yes,military_force=function()return force end,
        faction=function()return host end,is_besieging=no, logical_position_x=function()return 0 end,
        logical_position_y=function()return 0 end}
    local carrier={logical_position_x=function()return 3 end,logical_position_y=function()return 4 end,
        command_queue_index=function()return 256 end,faction=function()return r.owner end,in_settlement=no}
    local mf={has_general=yes,is_null_interface=no,general_character=function()return carrier end}
    local h={leader=8,force=356}
    values.ulu_batch_one.hunters={hunter=h}
    cm.get_character_by_cqi=function()return hunter end
    cm.get_military_force_by_cqi=function(_,key)if key==43 then return mf end end
    cm.cai_disable_movement_for_character=noop
    cm.enable_movement_for_character=noop
    cm.replenish_action_points=noop
    local orders={}
    function cm:attack_queued(_,k) orders[#orders+1]=k end
    function cm:force_attack_of_opportunity(a,b) assert(a==356) orders[#orders+1]=b end
    function cm:attack_region(_,id) orders[#orders+1]=id end
    cm.character_can_reach_character=no
    seven.pursue(host)
    assert(#orders==0 and not h.target)
    values.wh2_dlc09_books_of_nagash_1=43
    seven.pursue(host)
    seven.pursue(host)
    assert(#orders==1 and orders[1]=="character_cqi:256")
    turn=turn+1
    cm.character_can_reach_character=yes
    seven.pursue(host)
    assert(orders[2]==43)
    turn=turn+1
    values.wh2_dlc09_books_of_nagash_1="town1"
    function r:settlement() return carrier end
    seven.pursue(host)
    check("Mirror waits, queues one distant order, challenges a reachable force and retargets a settlement",
        #orders==3 and orders[3]=="town1")
    h.force=999
    seven.pursue(host)
    check("A replacement force never inherits a Book hunt",not values.ulu_batch_one.hunters.hunter)
end

for _,k in ipairs({"giant","renderers","cellars","waystone","curios","gallows","runaway",
                   "anvil","harpies","door","blackgrail","riddle","inn"}) do
    r=setup() six(r)
    local a=register(k)
    turn,roll=a.valid_from_turn-1,true
    assert(not a:is_valid(),k)
    turn=turn+1
    assert(a:is_valid()==r.key and cases[#cases]==a.chance_if_valid,k)
    r.owner.is_human=no
    assert(not a:is_valid())
    r.owner.is_human=yes
    assert(not a:is_valid({town1="occupied"}))
    world[2].ruin=false
    cm.random_number=function(_,n)assert(n==2) return 2 end
    local before=#cases
    check(k.." opens on turn "..turn..", one roll for two towns",a:is_valid()=="town2" and #cases==before+1)
end
for i=0,1 do
    r=place("giant",six)
    next_turn()
    assert(#dialogs==0 and forces[1].bundles.ulu_blocked_road)
    roll=true gold=499 next_turn()
    assert(dialogs[1]=="ulu_giant_no1")
    choose(1) assert(site(1) and gold==499)
    gold=500 next_turn() choose(i)
    check("Giant at 499 and 500 gold, choice "..i,not forces[1].bundles.ulu_blocked_road and
        (i==0 and gold==500 and site(1).phase=="fed" or i==1 and not site(1) and gold==0
        and r.study.duration==10 and r.study.wh_main_effect_technology_research_points==20))
    r=place("renderers",six)
    assert(forces[1].bundles.ulu_fat)
    next_turn()
    assert(cases[#cases]==3)
    site(1).request="renderers"
    gold=1999 next_turn() choose(1) assert(gold==1999)
    gold=2000 next_turn() choose(i)
    check("Renderers reject an unaffordable payment and settle once, choice "..i,
        i==0 and not site(1) and gold==12000 and not forces[1].bundles.ulu_fat
        or i==1 and site(1).phase=="kettles" and gold==0 and forces[1].bundles.ulu_fat)
    r=place("waystone",six)
    r.tz,r.vamp=1,0 next_turn() assert(#dialogs==0)
    r.tz=0 next_turn() choose(i)
    local wind=forces[1].bundles.ulu_stone_winds
    check("One corruption delays the Waystone, choice "..i,i==0 and site(1).phase=="restored" and not wind
        or i==1 and wind.wh3_main_effect_winds_of_magic_pool_cap==40 and r.bundles.ulu_rift.duration==0)
    if i==1 then
        for _,draw in ipairs({1,1,4}) do
            r.draw=draw next_turn()
            local b=r.bundles.ulu_rift
            assert(b["wh3_main_effect_corruption_"..(draw==1 and "chaos" or "skaven").."_buildings_bad"]==10)
            assert(draw==1 or not b.wh3_main_effect_corruption_chaos_buildings_bad)
        end
        cm:remove_faction_foreign_slots_from_region(1,1)
        check("Fissure replaces each draw and clears on demolition",not r.bundles.ulu_rift)
    end
    r=place("curios",six)
    local goods=site(1).goods
    assert(goods[1]~=goods[2] and goods[1]~=goods[3] and goods[2]~=goods[3])
    for n=1,15 do next_turn() assert((r.items or 0)==math.floor(n/5) and gold==20000-200*n) end
    choose(i)
    if i==0 then for n=1,10 do next_turn() assert(gold==17000-300*n) end end
    check("Three resources, item timing and market upkeep, choice "..i,r.items==4 and
        (i==0 and site(1).phase=="emporium" and site(1).goods==goods or i==1 and not site(1)))
    r=place("gallows",six)
    r.co=49 next_turn() assert(#dialogs==0)
    r.co=50+i next_turn() choose(i)
    check("Gallows at +49 and +"..r.co,i==0 and not site(1) and not forces[1].bundles.ulu_noose
        or i==1 and site(1).phase=="haunted" and forces[1].bundles.ulu_noose)
    r=place("runaway",six)
    battle() battle() battle() next_turn()
    assert(cases[#cases]==5 and #dialogs==0)
    site(1).count=100 battle() roll=true next_turn() choose(i)
    if i==0 then next_turn() end
    check("Hellcannon cap, upkeep and failed spawn, choice "..i,i==0 and site(1).phase=="chained" and gold==19950
        or i==1 and site(1).count==100 and site(1).must_spawn)
    r=place("anvil",six)
    for n=0,11 do
        local u=row("local")
        u.has_force_commander=yes
        u.force_commander=function()return lord end
        u.military_force,u.faction=lord.military_force,lord.faction
        u.recruitment_source_key=culture(n>0 and "province_recruitment" or "faction_recruitment")
        local ctx={unit=function()return u end}
        emit("UnitTrained",ctx) emit("UnitTrained",ctx)
        assert(r.bundles.ulu_training_anvil.wh3_dlc24_unit_stat_bonus_armour==10 and site(1).count==math.min(n,10))
    end
    assert(#dialogs==1) choose(i) next_turn()
    check("Anvil counts eleven local completions once and excludes global recruits, choice "..i,
        i==0 and gold==19900 or i==1 and not site(1) and r.items==1)
    assert(not r.bundles.ulu_training_anvil)
    assert((r.bundles.ulu_training_smiths~=nil)==(i==0))
    r=place("riddle",six)
    emit("ResearchCompleted",{faction=function() return r.foe end})
    assert(#dialogs==0)
    local ctx={faction=lord.faction}
    emit("ResearchCompleted",ctx) choose(i) emit("ResearchCompleted",ctx)
    check("Only the owner's next technology solves the riddle, choice "..i,#dialogs==1 and
        (i==0 and not site(1) and r.spawn==1 and r.xp==5 and traits.ulu_nearly==1
        and r.study.wh_main_effect_technology_research_points==-100 and r.study.duration==10
        or i==1 and site(1).phase=="befuddled"))
end
for i=0,2 do
    r=place("door",six)
    spy.is_embedded_in_military_force=yes finish() next_turn() assert(#dialogs==0)
    spy.is_embedded_in_military_force=no finish() next_turn() choose(i) finish() next_turn()
    check("Door visitor and permanent choice "..i,#dialogs==1 and (i==0 and not site(1) and r.xp==5 and traits.ulu_beyond==1
        or i==1 and site(1).phase=="sealed" or i==2 and site(1).phase=="untouched"))
end
-- Match the defeated force, including a released gun whose building is gone.
for _,kind in ipairs({"renderers","blackgrail","runaway"}) do
    for _,outcome in ipairs({"other force","survived","third party","winner"}) do
        r=place(kind=="runaway" and "tank" or kind,six)
        local pool={}
        function r.owner:mercenary_pool()return {mercenary_pool_units=function()return list(pool) end} end
        cm.add_unit_to_faction_mercenary_pool=function(_,_,key,_,n)
            assert(key=="wh_pro04_chs_art_hellcannon_ror_0" and n==1)
            pool[#pool+1]={unit_record=function()return {key=culture(key)} end}
        end
        local record=values.ulu_batch_one
        site(1).deployed=true
        record.hunts={[kind]={owner="test",host="foe",force=55,region="town1"}}
        local lookup=cm.get_faction
        cm.get_faction=function(self,k)if k=="foe" then return r.foe end return lookup(self,k) end
        cm.pending_battle=won
        cm.pending_battle_cache_num_attackers=function()return 1 end
        cm.pending_battle_cache_num_defenders=function()return 1 end
        cm.pending_battle_cache_get_attacker=function()return 100,outcome=="other force" and 56 or 55,"foe" end
        cm.pending_battle_cache_get_defender=function()return 42,1,outcome=="third party" and "elsewhere" or "test" end
        if outcome=="survived" then
            row("survivor")
            cm.get_military_force_by_cqi=function()return forces[1] end
        end
        battle()
        local won_by_player=outcome=="winner"
        local open=outcome=="other force" or outcome=="survived"
        assert((not not record.hunts[kind])==open)
        if kind=="blackgrail" then
            assert((site(1).phase=="blackgrave")==won_by_player)
        elseif kind=="runaway" then
            assert(#pool==(won_by_player and 1 or 0))
        else
            assert((dialogs[1]=="ulu_renderers")==won_by_player and #dialogs<=1)
        end
        check(kind.." hunt identity and reward, "..outcome,true)
    end
end
for _,outcome in ipairs({"sack","raze","occupy"}) do
    r=place("cellars",six)
    local foe={faction=function()return r.foe end, has_military_force=yes, military_force=lord.military_force,
        is_null_interface=no,has_region=yes,region=lord.region,in_settlement=no}
    local ctx={character=function()return foe end,garrison_residence=r.garrison_residence,previous_owner=culture("test"),
        occupation_decision_type=culture("occupation_decision_"..outcome)}
    local pb=cm:pending_battle()
    pb.attacker,pb.has_attacker=function()return foe end,yes
    cm.pending_battle=function()return pb end
    local raider=row("infantry")
    raider.uses_hitpoints_in_campaign=no
    local killed=0
    cm.kill_character=function(_,c,kill_force)assert(c==foe and kill_force) killed=killed+1 end
    forces[1].general_character=function()return foe end
    emit("PendingBattle")
    if outcome=="sack" then
        local delayed,callback={},cm.callback
        function cm:callback(fn) delayed[#delayed+1]=fn end
        emit("CharacterSackedSettlement",ctx)
        emit("CharacterSackedSettlement",ctx)
        cm.callback=callback
        check("First sack consumes powder once",raider.hp==75 and not site(1))
        -- Sacking swaps in the damaged lower level after the notification.
        r.hp=90
        for _,fn in ipairs(delayed) do fn() end
        check("Powder hits the replacement building once after downgrading",r.hp==40)
    else
        cm:remove_faction_foreign_slots_from_region(1,1)
    end
    emit("CharacterPerformsSettlementOccupationDecision",ctx)
    ctx.occupation_decision_type=culture("occupation_decision_raze")
    emit("CharacterPerformsSettlementOccupationDecision",ctx)
    check("Cellars and later razing after "..outcome,killed==(outcome=="raze" and 1 or 0))
end
r=place("harpies",six)
local victim=row("host")
victim.uses_hitpoints_in_campaign=no
lord.is_besieging=yes
next_turn()
assert(victim.hp==92)
cm.pending_battle_cache_faction_won_battle=no battle()
assert(site(1).count==3)
cm.pending_battle_cache_faction_won_battle=yes
for n=4,7 do battle() assert(site(1).count==math.min(6,n)) end
check("Roost attrition and six-flock cap",site(1).phase=="harpies6")
r=place("blackgrail",six)
for n=1,11 do next_turn() assert(site(1).count==math.min(n,10)) end
battle() next_turn()
assert(site(1).count==0)
lord.in_settlement=yes
for n=1,10 do next_turn() end
check("Knight resets after a battle and waits for a Lord",site(1).count==10 and site(1).must_spawn)
r=place("inn",six)
assert(site(1).story==-15)
for n=1,31 do r.draw=n next_turn() assert(site(1).story==n-16) end
check("One inn story per turn, both extremes included",r.bundles.ulu_lastnight.wh_main_effect_public_order_base==15)
end

-- Give the packed UI listener a native-looking settlement tree. No instrumented
-- version of the renderer or direct access to its local functions is needed.
if arg[1] == "tooltips" then
    local function component(id, text, children)
        local x = {children=children or {}, visible=true, text=text or ""}
        function x:Id() return id end
        function x:Find(i) return self.children[i+1] end
        function x:Visible() return self.visible end
        function x:SetVisible(v) self.visible=v end
        function x:ChildCount() return #self.children end
        function x:GetStateText() return self.text, "" end
        function x:SetStateText(t) self.text=t end
        function x:SetTooltipText(t) self.tooltip=t end
        function x:CurrentState() return self.state end
        function x:SetState(id) self.state=id self.text="dy_effect" end
        return x
    end
    local timer, rows, settlement_list
    local ready = true
    function is_uicomponent(uic) return uic ~= nil end
    UIComponent = function(x) return x end
    real_timer = {
        register_repeating=function(name) timer=name end,
        unregister=function(name) assert(timer==name) timer=nil end
    }
    local labels = dofile("labels.lua")
    common = {get_localised_string=function(k) return labels[k] or "" end}
    function find_uicomponent(parent, ...)
        local id=select(select("#",...),...)
        if id=="settlement_list" then return settlement_list end
        if id=="slots" or id=="building_information" then return parent:Find(0) end
        if id=="effects_list" then return rows end
        for _,child in ipairs(parent.children) do if child:Id()==id then return child end end
        return false
    end
    local function draw()
        emit("RealTimeTrigger",{string=timer})
    end
    do
        local home = place("pit")
        local function install_training(index, kind, phase)
            local record = register(kind)
            local region = world[index]
            cm:add_foreign_slot_set_to_region_for_faction(8,index,record.slot_key)
            MINOR_CULT_REGIONS[region.key] = record.key
            record.saved_data.status,record.saved_data.region_key = 1,region.key
            record:creation_event(region.key,turn)
            site(index).phase,region.level = phase,"ulu_"..phase.."_1"
        end
        install_training(2, "ribs", "bones")
        install_training(3, "range", "waaagh")
        local function offer(key)
            local card = component(key.."_recruitable","Left-click")
            card.IsDisabled = no
            function card:SetTooltipText() error("Must never edit a recruitment card") end
            return card
        end
        local sword,gun,knight = offer("wh_main_emp_inf_swordsmen"),offer("wh_main_emp_art_mortar"),offer("wh_main_emp_cav_empire_knights")
        local locked = offer("wh_main_emp_inf_greatswords")
        locked.IsDisabled = yes
        local cards = component("list_box",nil,{sword,gun,knight,locked})
        cards.VisibleFromRoot = yes
        local previous = find_uicomponent
        local panel = component("recruitment_options")
        local title, body = component("dy_title"), component("dy_text")
        local box = component("ulu_training_details",nil,{title,body})
        local made
        local px, py, height, width = 735,525,88,1984
        function panel:Position()return px,py end
        function panel:Dimensions()return 706,1185 end
        function cards:Dimensions()return width,1116 end
        function box:Dimensions()return 430,height end
        function box:PropagatePriority(p)self.priority=p end
        function box:RegisterTopMost()assert(not self.registered) self.registered=true end
        function box:RemoveTopMost()assert(self.registered) self.registered=false end
        function box:GetDockOffset()return self.x,self.y end
        function box:SetDockOffset(x,y)self.x,self.y=x,y end
        function box:SetDockingPoint(v) assert(v==1) end
        function box:SetInteractive(v)self.interactive=v end
        body.SetInteractive,title.SetInteractive=box.SetInteractive,box.SetInteractive
        function core:get_or_create_component(id,layout,root)
            assert(root==cards and id==box:Id() and layout=="ui/common ui/tooltip_centred_title_and_text")
            local first=not made
            made=true
            return box,first
        end
        find_uicomponent = function(root, name, units, list)
            if root==cards and name==box:Id() then return made and box end
            if root==cards and name==panel:Id() then return panel end
            if root==box then return previous(root,name) end
            assert(root==panel and name=="local1" and units=="unit_list" and list=="list_box")
            return cards
        end
        core.is_ui_created = yes
        function core:get_ui_root()return cards end
        function cm:get_local_faction_name()return "test" end
        function cm:get_campaign_ui_manager()return {get_char_selected_cqi=function()return 102 end}end
        function cm:get_character_by_cqi(i) assert(i==102) return lord end
        site(1).count=2
        local function refresh(card)
            for _,c in ipairs(cards.children) do c.state = card == c and "hover" or "active" end
            emit("RealTimeTrigger",{string="ulu_training_offers"})
        end
        emit("PanelOpenedCampaign",{string="units_recruitment"})
        assert(timer=="ulu_training_offers")
        refresh(sword)
        assert(made and box:Visible() and box.x==873 and box.y==409)
        assert(box.interactive==false and title.interactive==false and body.interactive==false)
        assert(title.text=="Local training")
        local prior=body.text
        assert(prior:find("Melee infantry trained: 2/3") and prior:find("Armour: %+24") and not prior:find("Ammunition"))
        refresh(sword)
        assert(body.text==prior)
        -- 2560x1440 at 160%, encamped, local and global lists both open.
        px,py,height=775,221,254
        refresh(sword)
        check("Tall training notes clear the treasury and both recruitment rows",
            box.x>px+706 and box.x+430<width and box.y>=py and box.y+height<606
            and box.registered and box.priority>0 and body.text==prior)
        width=1710
        refresh(sword)
        assert(box.x+430<width and box.y+height<606)
        px,py,height,width=735,525,88,1984
        refresh(gun)
        assert(box.x==873 and box.y==409)
        assert(body.text:find("Ammunition: %+20%%") and body.text:find("Armour: %+24"))
        refresh(knight)
        assert(title.text=="The Bones of the Storm" and body.text=="[[col:green]]Armour: +24[[/col]]")
        refresh(locked)
        assert(not box:Visible() and not box.registered)
        refresh(sword)
        assert(box:Visible() and body.text==prior)
        refresh(nil)
        assert(not box:Visible())
        local owner=home.owner
        home.owner={name=function()return "other" end}
        refresh(sword)
        assert(not box:Visible())
        home.owner=owner
        refresh(gun)
        assert(box:Visible())
        emit("PanelClosedCampaign",{string="units_recruitment"})
        check("Only the hovered, eligible local offer gets a separate training note",not timer and not box:Visible() and not box.registered
            and sword.text=="Left-click" and gun.text=="Left-click" and locked.text=="Left-click")
        -- The engine repeats the cairn in Global and on enemy land in
        -- encampment. Drive panel opening as well as the later refresh.
        home=place("cairn",prepare)
        core.is_ui_created=yes
        function core:get_ui_root()return cards end
        function cm:get_local_faction_name()return "test" end
        function cm:get_campaign_ui_manager()return {get_char_selected_cqi=function()return 102 end} end
        function home.owner:region_list()return list({home,world[2]}) end
        prepare(world[2])
        function cm:get_character_by_cqi(i) assert(i==102) return lord end
        world[2].ruin=false
        local function panel_row(id,state,extra)
            local label=component("tx_header")
            label.state=state
            local unit=offer("wh_main_dwf_inf_slayers")
            local line=component("list_box",nil,{unit,extra})
            line.VisibleFromRoot=yes
            local row=component(id,nil,{label,line})
            row.VisibleFromRoot=row.Visible
            panel.children[#panel.children+1]=row
            return row,unit,label
        end
        local global,abroad=panel_row("global","global",sword)
        local local_row,at_home,label=panel_row("local1","foreign_slots")
        local ordinary,original=panel_row("local2","local")
        local finder=find_uicomponent
        find_uicomponent=function(parent,...)
            if parent==cards or parent==box then return finder(parent,...) end
            if parent==panel and select("#",...)>1 then return cards end
            return previous(parent,...)
        end
        emit("PanelOpenedCampaign",{string="units_recruitment"})
        check("Opening Recruit Units removes the extra global offer and labels the local queue",
            global:Visible() and sword:Visible() and not abroad:Visible() and local_row:Visible()
            and at_home:Visible() and label.text=="The Slayer’s Cairn" and original:Visible())
        local region=lord.region
        function lord:region() return world[2] end
        world[2].province_name=function()return "elsewhere" end
        world[2].inn="wh_main_dwf_slayer_1"
        abroad:SetVisible(true)
        refresh(nil)
        check("A distant shrine still supplies Global but the cairn cannot supply a different province",
            abroad:Visible() and not at_home:Visible() and not local_row:Visible() and original:Visible())
        local_row:SetVisible(true)
        at_home:SetVisible(true)
        world[2].province_name=home.province_name
        world[2].owner={name=function()return "enemy" end}
        refresh(nil)
        check("Encamping in an enemy region of the same province gives no cairn orders",
            not at_home:Visible() and ordinary:Visible() and original:Visible())
        lord.region=region
        emit("PanelClosedCampaign",{string="units_recruitment"})
        core.get_or_create_component=nil
        find_uicomponent=previous
    end
    local function hover(key, region)
        function core:is_ui_created() return ready end
        core.get_ui_root=function() return settlement_list end
        local effect="ulu_tip_"..key
        local text=common.get_localised_string("effects_description_"..effect):gsub("%%%%","%%")
        assert(text~="" or key=="control",key)
        local row=component("building_info_generic_entry0","[[col:green]]"..text.."[[/col]][[img:icon_tooltip_available]][[/img]]")
        rows=component("effects_list",nil,{row,component("building_info_generic_entry1","unrelated")})
        local slot=component("foreign",nil,{component("tip")})
        local town=component("CcoCampaignSettlement"..(region or "town1"),nil,{component("slots",nil,{slot})})
        settlement_list=component("settlement_list",nil,{town})
        emit("PanelOpenedCampaign",{string="settlement_panel"})
        assert(timer)
        local before=gold
        local rolls, dialogs_before, count=#cases, #dialogs, site(1).count
        for i=1,4 do draw() end
        assert(gold==before and #cases==rolls and #dialogs==dialogs_before and site(1).count==count)
        assert(rows.children[2].text=="unrelated")
        return row
    end
    local function leave()
        emit("PanelClosedCampaign",{string="settlement_panel"})
        assert(not timer)
    end
    for _,tomb in ipairs({false,true}) do
        r=place("guardians",prepare)
        if tomb then function r.owner:subculture() return "wh2_dlc09_sc_tmb_tomb_kings" end end
        local function capacity(on)
            for _,key in ipairs({"statues","statues_bows"}) do
                assert(hover(key).visible==on)
                leave()
            end
        end
        capacity(tomb)
        r.under=true next_turn()
        capacity(tomb)
        assert(hover("silent").text:find("cannot join a sally"))
        leave()
        assert(hover("awaken").visible)
        leave()
        r.wall=false next_turn()
        capacity(false)
        assert(not hover("awaken").visible)
        leave()
        assert(hover("silent").text:find("[[col:red]]Restore the settlement walls",1,true))
        leave()
        site(1).awake=true
        r.wall=true next_turn()
        capacity(tomb)
        check("Guardian tooltip retires the trigger, Tomb Kings "..tostring(tomb),not hover("awaken").visible)
        leave()
    end
    do
        r=place("cairn",prepare)
        assert(hover("hunt").text:find("Win a battle in this province"))
        leave()
        assert(not hover("slayer_rank").visible)
        leave()
        site(1).must_spawn=true
        assert(not hover("hunt").visible)
        leave()
        for _,cause in ipairs({"third party","target lost","wounded"}) do
            test_hunt("cairn","ulu_hunter",cause)
            local row=hover("hunt")
            if cause=="wounded" then
                assert(row.visible and row.text:find("Destroy the Beastlord’s army"))
            else
                assert(not row.visible and not traits.ulu_hunter)
            end
            leave()
        end
        check("the objective is only visible while the Beastlord is on the map",true)
    end
    local function threshold(kind, prepare_site, key, field, cases)
        r=place(kind,prepare_site)
        local label=hover(key)
        label.Id=function()return "entry_effect0" end
        for _,pair in ipairs(cases) do
            r[field]=pair[1]
            draw()
            assert(label:CurrentState()==(pair[2] and "active" or "inactive"),kind.." "..pair[1])
            assert(label.text~="dy_effect")
        end
        leave()
    end
    local function from(n) return {{n-1,false},{n,true},{n+1,true},{n-1,false}} end
    threshold("loaf",nil,"decision_loaf","co",from(25))
    threshold("loaf",nil,"control","co",{{-51,true},{-50,false},{-49,false}})
    threshold("lanterns",nil,"lit","co",from(50))
    threshold("observatory",nil,"winds","tz",from(50))
    do
        r=place("roost")
        local count=roost_targets()
        local row=hover("crow")
        for _,pair in ipairs({{0,0},{1,3},{3,5},{8,10},{10,10},{2,4},{0,0}}) do
            count(pair[1])
            draw()
            assert(row.text:find("\n"..pair[2].."% chance of an event at the start of your turn.",1,true))
            assert(row.text:find("icon_tooltip_available",1,true))
        end
        check("Roost chance follows changes while open without rolling",#cases==0 and not site(1).last)
        leave()
    end
    r=place("observatory")
    local row=hover("alignment")
    -- UI teardown can overlap a final tooltip timer tick. A new root
    -- must resume normal rendering without carrying a stale component.
    local root, previous = core.get_ui_root, row.text
    ready = false
    core.get_ui_root = function() error("access before UICreated") end
    draw()
    ready = true
    core.get_ui_root = noop
    draw()
    assert(row.text == previous)
    core.get_ui_root = root
    for _,tz in ipairs({0,49,50,51,100}) do
        r.tz=tz
        draw()
        assert(row.visible and row.text:match("An Unfortunate Alignment") and row.text:match("this region")
            and row.text:match("3%% chance at the start of your turn")
            and row.text:match("negative trait") and not row.text:match("Corrupted by Tzeentch")
            and not row.text:match("%+100"))
    end
    check("Observatory trait warning stays visible either side of the Winds threshold",
        #cases==0 and not next(traits) and not next(r.bundles))
    leave()
    threshold("caps",nil,"decision_caps","surplus",from(4))
    do
        -- Ordinary entries in the order supplied by the game. The colour
        -- of the scripted miscast penalty is nested inside a green tag.
        local function entry(index, text, y, height)
            local widget=component("building_info_generic_entry"..index,text)
            function widget:Position() return 50,y end
            function widget:Bounds() return 400,height end
            function widget:MoveTo(x,top) assert(x==50) y=top end
            return widget
        end
        local function top(widget) return select(2,widget:Position()) end
        for _,phase in ipairs({"caps","growers","squigs"}) do
            r=place("caps",function(a)a.surplus=4 end)
            if phase~="caps" then choose(phase=="growers" and 0 or 1) end
            hover("decision_caps")
            local miscast=entry(1,"[[col:green]][[col:red]]Miscast[[/col]][[/col]]",100,49)
            local control=entry(2,"[[col:red]]Control[[/col]]",149,31)
            local winds=entry(3,"[[col:green]]Winds[[/col]]",180,68)
            rows.children={miscast,control,winds}
            for i=1,3 do
                draw()
                if phase=="squigs" then
                    assert(top(miscast)==100 and top(control)==149 and top(winds)==180)
                else
                    assert(top(winds)==100 and top(miscast)==168 and top(control)==217)
                end
            end
            leave()
        end
        check("Caverns group the Winds entries once and leave other tooltips alone",true)
    end
    threshold("pits",four,"rampage","rats",{{99,false},{100,true}})
    threshold("burrow",five,"breach","rats",{{99,false},{100,true}})
    threshold("burrow",five,"tunnel","rats",{{99,false},{100,true}})
    threshold("cauldron",five,"decision_cauldron","fever",from(50))
    threshold("prophet",four,"faith","co",{{-1,true},{0,false},{1,false}})
    threshold("prophet",four,"prophecy","co",{{99,false},{100,true}})
    threshold("prophet",function(a) four(a) a.co=100 a.rats=1 end,"prophecy","rats",{{1,false},{0,true},{1,false}})
    check("thresholds refresh in place and retain their captions",true)
    r=place("prophet",four)
    local warning=hover("prophecy")
    warning.Id=function()return "entry_effect0" end
    r.co,r.rats=60,15
    draw()
    assert(warning:CurrentState()=="inactive")
    site(1).request="doom"
    draw()
    assert(warning:CurrentState()=="active" and warning.text:match("decision"))
    site(1).request,site(1).must_spawn=nil,true
    draw()
    assert(warning:CurrentState()=="active" and warning.text:match("invading"))
    site(1).must_spawn,site(1).deployed=nil,true
    draw()
    check("the invasion warning stays active if Control or corruption changes after the prophecy",
          warning:CurrentState()=="active" and warning.text:match("col:red") and warning.text:match("invading"))
    leave()
    r=place("coach")
    row=hover("flasks")
    assert(row.text:match("0/3") and row.text:match("icon_tooltip_available"))
    battle() battle() draw()
    assert(row.text:match("2/3"))
    leave()
    assert(hover("flasks").text:match("2/3"))
    leave()
    assert(hover("flasks","town2").text:match("Blood flasks filled 0/3"))
    leave()
    local original=r.owner
    r.owner={name=function()return "other" end}
    assert(hover("flasks").text:match("Blood flasks filled 0/3"))
    leave()
    r.owner=original
    battle() choose(1)
    check("native hover refreshes 0 to 2 flasks, ignores other towns and owners, preserves one pending choice",
          site(1).phase=="remains" and #dialogs==1)
    r=place("zoo",prepare)
    row=hover("risk")
    local unit=component("unit_1",nil,{component("unit_name","War Hydra"),component("garrison_size","1")})
    local entries=component("entry_parent",nil,{unit})
    table.insert(rows.children,component("building_info_garrison_effects",nil,{entries}))
    draw() draw()
    check("the tooltip leaves the native roster and quantity untouched",unit.visible and entries:ChildCount()==1
        and unit.children[1].text=="War Hydra" and unit.children[2].text=="1")
    entries.children={}
    draw()
    assert(entries:ChildCount()==0)
    entries.children={unit,component("unit_2",nil,{component("unit_name","Feral Carnosaur"),component("garrison_size","1")}),
        component("unit_3",nil,{component("unit_name","Feral Manticore"),component("garrison_size","1")})}
    draw() draw()
    check("no synthetic unit rows for absent, partial or full native lists",entries:ChildCount()==3
        and entries.children[1]==unit and entries.children[3].children[1].text=="Feral Manticore")
    leave()
    r=place("inn")
    row=hover("lastnight")
    for _,n in ipairs({-15,-11,-10,-6,-5,-1,0,1,5,6,10,11,15}) do
        site(1).story=n
        draw() draw()
        assert(row.text:find(string.format("%+d",n),1,true),row.text)
        assert(site(1).story==n)
    end
    check("inn hovers show the current result without rerolling",row.text:match("Judy"))
    leave()
    r=place("runaway")
    row=hover("decision_runaway")
    for _,n in ipairs({2,5,100}) do
        site(1).count=n
        draw() draw()
        assert(row.text:find(n.."%",1,true),row.text)
    end
    check("the Hellcannon tooltip follows the defensive battle count",site(1).count==100)
    leave()
    r=place("blackgrail")
    site(1).count=10
    row=hover("peace")
    check("the peaceful Knight tells the player when a Lord is missing",row.text:find("Garrison a Lord",1,true))
    leave()
    r=place("crown")
    row=hover("rising")
    assert(row.text:match("2%%"))
    site(1).spent=true
    draw()
    check("spent camp drops the event chance in place",not row.visible)
    leave()
    row=hover("investigate")
    assert(row.visible and row.text:find("outside an army in this region",1,true))
    leave()
    for _,request in ipairs({"investigate","rise"}) do
        site(1).spent=false
        site(1).request,site(1).pending=request,"ulu_"..request
        for _,key in ipairs({"investigate","rising"}) do
            row=hover(key)
            local visible=(key=="investigate")==(request=="investigate")
            assert(row.visible==visible)
            if visible then
                local text=request=="investigate" and "Your investigator awaits a decision" or "The Red Crown awaits your decision"
                assert(row.text:gsub("%[%[.-%]%]","")==text,row.text)
            end
            leave()
        end
    end
    check("each Red Crown decision replaces both triggers with one neutral prompt",#dialogs==0 and #cases==0)
    r=place("scrap")
    row=hover("scrap")
    local function chance(n)
        assert(row.text:find(n.."% chance at the start of your turn for the Gnoblars to finish their contraption",1,true),row.text)
        assert(not row.text:find("Scraplauncher"))
    end
    chance(2)
    battle() battle() battle() draw()
    chance(5)
    site(1).count=99
    battle() battle() draw()
    chance(100)
    check("scrap construction stops at 100 percent without a hover roll",row.text:match("100%%") and #cases==0)
    leave()
    r=place("bell",four)
    local s=site(1)
    s.count,r.rats,s.phase,r.level=2,50,"bell70","ulu_bell70_1"
    row=hover("tolls")
    assert(row.text:match("Tolls heard 2/13") and row.tooltip:match("Skaven corruption 50/100"))
    leave()
    row=hover("receipts")
    assert(row.text:match("650 gold"))
    s.count,r.rats=3,40
    draw()
    assert(row.text:match("520 gold"))
    leave()
    row=hover("tolls")
    check("same Bell price still reads current tolls and corruption",row.text:match("3/13") and
          row.tooltip:match("Skaven corruption 40/100") and #cases==0)
    leave()
    assert(hover("tenth"):Visible())
    s.count=10
    draw()
    assert(not rows.children[1]:Visible())
    leave()
    assert(hover("ring"):Visible())
    s.count=12
    draw()
    check("Bell retires the tenth toll prompt and the first twelve corruption gains",not rows.children[1]:Visible())
    leave()
    r=place("zoo",prepare)
    row=hover("risk")
    cases={}
    for _,v in ipairs({{-51,25},{-50,10},{-49,10},{-1,10},{0,0},{1,0},{-1,10},{-51,25}}) do
        r.co=v[1]
        cm.test_timers.ulu_menagerie_control()
        draw()
        assert(row.text:find("[[col:yellow]]"..v[2].."% chance of an event at the start of your turn.[[/col]]",1,true),row.text)
        assert(r.bundles.ulu_menagerie.ulu_progress_risk==v[2])
    end
    leave()
    assert(#cases==0 and gold==20000)
    cm:remove_faction_foreign_slots_from_region(8,1)
    next_turn()
    check("live Menagerie notices agree without rolls or payments and stop on demolition",
        not cm.test_timers.ulu_menagerie_control and not r.bundles.ulu_menagerie and gold==20000)
    r=place("pit",five)
    site(1).count=2
    row=hover("champions")
    assert(row.text:match("2/3") and row.text:match("champion"))
    site(1).count,site(1).winner=0,true
    draw()
    leave()
    check("new cycle clears the champion warning and first unlock",row.text:match("0/3") and not hover("prize").visible)
    leave()
    for _,nurgle in ipairs({false,true}) do
        for i=0,1 do
            r=place("cauldron",function(a) five(a) a.fever=49 end)
            if nurgle then r.owner.subculture=culture("wh3_main_sc_nur_nurgle") end
            row=hover("brew")
            assert(row.text:match(nurgle and "Infections %+100" or "Growth −40") and #dialogs==0)
            leave()
            r.fever=50 next_turn()
            assert(hover("decision_cauldron").text:match("decision"))
            leave()
            choose(i)
            if i==1 then
                assert(hover("brew").text:match(nurgle and "Infections %+200" or "Growth −40"))
                leave()
            else
                assert(site(1).phase=="hospital")
            end
        end
    end
    check("both Cauldron outcomes at 50 for Nurgle and other owners",true)
    r=place("brood",prepare)
    assert(not hover("squig_hire").visible)
    leave()
    assert(not hover("appetite").visible)
    leave()
    assert(hover("release").text:match("at least 1 brood"))
    leave()
    site(1).count=2
    assert(hover("broods").text:match("Broods ready 2/3"))
    leave()
    assert(hover("appetite").text:match("Growth −40"))
    leave()
    assert(hover("hatching").text:match("Population Surplus"))
    leave()
    assert(hover("release").text:match("An event is triggered when this settlement is besieged or assaulted%."))
    leave()
    site(1).siege=true
    assert(not hover("release").visible)
    leave()
    r.surplus,site(1).excess=5,220
    assert(hover("hatching").text:match("220/1875"))
    leave()
    site(1).count=3
    assert(not hover("hatching").visible)
    leave()
    assert(hover("broods").text:match("3/3 · Pens full"))
    leave()
    r.owner.subculture=culture("wh_main_sc_grn_greenskins")
    assert(hover("squig_hire").text:match("Colossal Squig"))
    leave()
    r=place("range",four)
    r.owner.subculture=culture("wh_main_sc_grn_greenskins")
    assert(hover("divers").text:match("×3"))
    leave()
    r.owner.subculture=culture("wh_main_sc_dwf_dwarfs")
    assert(hover("divers").text:match("×2"))
    leave()
    check("Greenskin brood hiring and owner-specific Doom Diver allowance",true)
    r=place("lanterns")
    site(1).decided=true
    values.ulu_batch_one.lights={province=r:province_name(),owner=site(1).owner,expires=turn+5}
    row=hover("attack")
    assert(row.text:match("−30 ambush success") and row.text:match("−5 Stealth") and row.text:match("5 more turns"))
    turn=turn+4
    draw()
    assert(row.text:match("1 more turn") and not row.text:match("dilemma"))
    turn=turn+1
    draw()
    check("Lantern Road shows the remaining enemy penalty and removes it on expiry",not row.visible)
    leave()
    r=place("nest",four)
    row=hover("hatchlings")
    assert(row.text:match("first two") and row.text:match("−3 Control"))
    battle() draw()
    assert(row.text:match("second hatch") and row.text:match("−15 growth"))
    battle() draw()
    check("the Wyvern costs are prospective only while a defender can still hatch",
          not row.visible and site(1).phase=="pair")
    leave()
    r=place("market",four)
    site(1).found=true
    row=hover("convoy")
    check("the stranded convoy names the visiting Lord and hints at a trait",
          row.text:match("End a turn") and row.text:match("Lord") and row.text:match("trait"))
    leave()
    r=place("maw",four)
    row=hover("feast")
    assert(row.text:match("3 and 6") and row.text:match("12 places"))
    r.inn="wh_main_emp_farm_basic_1"
    next_turn() draw()
    assert(row.text:match("at 6 places") and not row.text:match("3 and 6"))
    for i=1,3 do next_turn() end
    draw()
    check("the first two Maw events retire, the recurring heal and surplus remain visible",
          not row.text:match("One%-off") and row.text:match("Maw once") and row.text:match("10%%") and row.text:match("carry over"))
    leave()
    r=place("warshrine",five)
    row=hover("voice")
    assert(row.text:match("field armies") and row.text:match("dilemma") and row.text:match("trait"))
    site(1).count=3
    draw()
    check("third Favour switches from field armies to a visiting Lord",
          row.text:match("Lord") and row.text:match("next turn") and row.text:match("trait") and not row.text:match("field armies"))
    leave()

    r=place("muster")
    row=hover("decision_muster")
    assert(row.text:match("in 5 turns") and row.text:match("defend"))
    next_turn(4) draw()
    assert(row.text:match("next turn") and #dialogs==0)
    next_turn() draw()
    assert(row.text:match("decision awaits") and #dialogs==1)
    leave()
    r=place("muster")
    battle()
    check("Muster counts down, and a successful defence brings the decision forward",
          hover("decision_muster").text:match("decision awaits") and #dialogs==1)
    leave()

    r=place("dragon")
    row=hover("challenge")
    assert(row.text:find("In 3 turns, an event will trigger if one of your Lords is in this region.",1,true))
    next_turn() draw()
    assert(row.text:match("In 2 turns") and #dialogs==0)
    next_turn() draw()
    assert(row.text:match("Next turn") and #dialogs==0)
    r.characters_in_region=function()return list({}) end
    next_turn() draw()
    assert(row.text:find("An event will trigger when one of your Lords is in this region.",1,true))
    move() draw()
    assert(row.text:match("awaits your answer") and #dialogs==1)
    site(1).host="challenger"
    draw()
    check("only an accepted duel reveals the Blood Dragon objective",
          row.text:match("Defeat the Blood Dragon") and not row.text:match("event will trigger"))
    leave()

    r=place("workshop")
    row=hover("decision_workshop")
    assert(row.text:find("A dilemma is triggered after 5 turns without recruiting artillery in this province (0/5).",1,true))
    assert(row.text:find("icon_tooltip_available",1,true) and row.tooltip==nil)
    next_turn(4) troops(false) draw()
    assert(row.text:match("4/5"))
    local resolve_idle
    function cm:callback(fn) resolve_idle=fn end
    next_turn() troops(true) resolve_idle() draw()
    assert(row.text:match("0/5") and #dialogs==0)
    next_turn(5) resolve_idle() draw()
    check("Workshop timer resets on the last day and hides the counter and eye when a decision is due",
          row.text:match("decision awaits") and #dialogs==1 and row.tooltip=="" and not row.text:find("icon_tooltip_available",1,true))
    leave()

    r=place("akshina")
    row=hover("training")
    assert(row.text:match("5%%") and row.text:match("20%%") and not row.text:match("%%%%"))
    next_turn()
    lord.in_settlement=yes
    next_turn()
    roll=true
    next_turn()
    check("Akshina field and garrison odds match the actual rolls, success ends the rolls",
          #cases==3 and cases[1]==5 and cases[2]==20 and cases[3]==20 and traits.wh3_trait_assassins_training==1)
    next_turn()
    assert(#cases==3)
    leave()

    r=place("loaf")
    r.co=25
    next_turn() choose(1)
    row=hover("follow_up")
    check("retained bakers show an interval measured from the offer and keep the date secret",
          row.text:match("10–20 turns after") and not row.text:match("cult") and site(1).due==turn+10)
    leave()
    r=place("kitchen",prepare)
    cm:grant_unit_to_character(lord,"patient")
    forces[1].roster[1].hp=60
    next_turn() next_turn()
    assert(hover("joints").text:match("2/3"))
    leave()
    next_turn()
    assert(site(1).phase=="regulars" and hover("dinner").text:match("below full strength"))
    leave()
    assert(not hover("stock"):Visible())
    leave()
    site(1).stock=2
    assert(not hover("joints"):Visible())
    leave()
    local offer=hover("stock")
    assert(offer.text:match("Waiting 2") and offer.text:match("hire them for free"))
    leave()
    local guest=hover("dinner")
    assert(guest.text:match("stopped"))
    site(1).stock=1
    draw()
    check("repeat feasts pause at capacity and restore their trigger when space opens",
          guest.text:match("below full strength"))
    leave()
    site(1).stock=0
    local recruited=hover("stock")
    assert(recruited.text:match("Waiting 0") and not recruited.text:match("hire"))
    leave()

    for _,counts in ipairs({false,true}) do
        r=place("field",four)
        if counts then r.owner.subculture=culture("wh_main_sc_vmp_vampire_counts") end
        for i=1,3 do next_turn() end
        row=hover("roll_call")
        assert(row.text:match("fourth") and site(1).count==3)
        leave()
        next_turn()
        row=hover("roll_call")
        assert(row.text:match("next turn") and site(1).phase=="field4")
        check("Restless Dead at 4/4 warns only threatened owners, Vampire Counts "..tostring(counts),
              (row.text:match("hostile")~=nil)~=counts)
        leave()
        row=hover("pyre")
        check("only a hostile muster offers a trait, Vampire Counts "..tostring(counts),
              row.visible~=counts and row.text:match("Keeper of the Pyre"))
        leave()
    end
end
end
