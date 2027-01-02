-- Only primitive values, region keys and campaign IDs go in the saved state.
do
    local current = batch.current
    local function gift(c, key)
        if c and not c:is_null_interface() and not c:has_trait(key) then
            cm:force_add_trait(cm:char_lookup_str(c), key, true, 1)
        end
    end
    local function meter(name, n)
        return {"ulu_progress_" .. name, "region_to_region_own", n}
    end
    local function clear(s, name) cm:remove_effect_bundle_from_region("ulu_" .. name, s.key) end
    local bundles = {
        cask={"contract"}, cairn={"contract"}, gyro={"aviation","hangar"}, zoo={"menagerie"},
        loft={"birds"}, kitchen={"pantry"}, arrears={"account","bridge_road"}, plaque={"letters"},
        guardians={"watch"}, brood={"tunnels"}
    }
    local function risk(r)
        local order = r:public_order()
        return order < -50 and 25 or order < 0 and 10 or 0
    end
    third.escape_risk = risk

    -- Control can cross a threshold between turns without a campaign event.
    -- Keep the region's meter current independently of the local player's UI.
    local watch, last_risk = "ulu_menagerie_control", nil
    local function show_risk(s, r)
        local chance = risk(r)
        if last_risk == nil then
            -- Only this site's old saves used the recruitment bundle for Control.
            clear(s, "contract")
            cm:repeat_callback(function()
                local home = active(s)
                if home then show_risk(s, home) end
            end, 0.5, watch)
        end
        if chance ~= last_risk then
            region_effect(r, "menagerie", 0, {meter("risk", chance)})
            last_risk = chance
        end
    end
    -- A winning sally, relief force or withdrawal can lift a siege partway
    -- through the owner's turn. Watch only the window in which the six
    -- defenders are stood down. Never rebuild a garrison mid-battle.
    local siege_watch = "ulu_guardians_siege"
    local function statues(s, r, defending)
        local walls = r:settlement():is_walled_settlement()
        local sally = walls and not s.awake and not defending and r:owning_faction():is_factions_turn()
            and r:garrison_residence():is_under_siege()
        local phase = (not walls or sally) and "silent" or s.awake and "awake" or "guardians"
        if phase ~= s.phase and not transform(s, phase) then return end
        cm:remove_callback(siege_watch)
        if sally then
            cm:repeat_callback(function()
                local home = active(s)
                if not home then cm:remove_callback(siege_watch)
                elseif not cm:is_processing_battle() and not home:garrison_residence():is_under_siege() then
                    statues(s,home)
                end
            end,0.5,siege_watch)
        end
        if not walls then clear(s,"watch")
        elseif r:owning_faction():subculture()==third.tmb then
            region_effect(r, "watch", 0, {
                {"wh2_dlc09_effect_unit_cap_tmb_mon_ushabti_0","region_to_faction_own",2},
                {"wh2_dlc09_effect_unit_cap_tmb_mon_ushabti_1","region_to_faction_own",2}})
        end
    end
    local defend = "region_to_force_own_regionwide_if_garrison"
    -- Stock, cooldown and fielded regiments belong to the game. Each
    -- completed building only supplies access and its own recruit rank.
    local function regiment(s, grant, name)
        local f = cm:get_faction(s.owner)
        if not f or f:is_null_interface() then return end
        local key, source = third[name], "ulu_" .. name
        local unit = batch.pool_entry(f, key)
        if not grant then
            if unit then cm:set_mercenary_pool_unit_scripted_capacity_bonus(unit, -1, source) end
            cm:remove_effect_bundle(source, s.owner)
            return
        end
        if not s[name] then
            if name == "caskguard" then
                clear(s, "contract")
                s.hired = nil
            end
            if unit then cm:set_mercenary_pool_unit_scripted_capacity_bonus(unit, 0, source) end
            s[name] = true
        end
        if not unit then
            cm:add_unit_to_faction_mercenary_pool(f, key, "wh_dlc04_emp_units_of_renown_pool",
                1, 100, 1, 0.1, "", "", "", true, key)
        end
        if not f:has_effect_bundle(source) then
            local rank = cm:create_new_custom_effect_bundle(source)
            rank:set_duration(0)
            rank:add_effect(source .. "_rank", "faction_to_faction_own", 9)
            cm:apply_custom_effect_bundle_to_faction(rank, f)
        end
    end

    local function aviation(s, r)
        -- A completed order may be reported twice, or the foreign slot may
        -- be busy. Keep a failed conversion pending across turns and loads.
        local completed = s.repaired and s.phase == "gyro" and transform(s, "airfield")
        if completed then s.repaired, s.buildings = nil, nil end
        local field = s.phase == "airfield"
        region_effect(r, "aviation", 0, {{"ulu_gyro_charge",
            field and "region_to_force_own_provincewide" or defend, 1}})
        if field then
            if not s.bellringers or s.reserve then
                -- Old saves may still be waiting for a free slot in an army.
                clear(s, "hangar")
                s.reserve = nil
            end
            regiment(s, true, "bellringers")
        end
        if completed then incident(r, "flight") end
    end

    -- Retire the per-army modifiers tracked by r2.11 saves.
    local function clear_old_crossing(s)
        for _,id in ipairs(s.moving or {}) do
            local force=cm:get_military_force_by_cqi(id)
            if force and not force:is_null_interface() and force:has_effect_bundle("ulu_crossing") then
                cm:remove_effect_bundle_from_force("ulu_crossing",id)
            end
        end
        s.moving=nil
    end
    -- The minor cult owns the slot. Put movement on the host region so
    -- the game uses the settlement owner's armies and enemies at turn start.
    local bridge_bonus = {{"wh2_main_effect_force_own_campaign_movement_range","region_to_force_own",30}}
    local toll_penalty = {{"wh2_main_effect_force_enemy_campaign_movement_range","region_to_force_enemy",-50}}
    function third.sync(s, r)
        if s.kind == "gyro" then
            aviation(s, r)
        elseif s.kind == "loft" then
            region_effect(r, "birds", 0, {{"ulu_loft_charge", defend, 1}})
        elseif s.kind == "kitchen" then
            local effects = {{"wh_main_effect_force_all_campaign_replenishment_rate","region_to_force_own",20}}
            if s.phase == "kitchen" or third.vacancies(s) > 0 then
                effects[#effects+1] = meter("joints", s.count)
            end
            if (s.stock or 0) > 0 then effects[#effects+1] = meter("stock", s.stock) end
            region_effect(r, "pantry", 0, effects)
        elseif s.kind == "brood" then
            local effects = {meter("broods", s.count)}
            if s.count > 0 then
                effects[2] = {"wh_main_effect_province_growth_building", "region_to_province_own", -20*s.count}
            end
            region_effect(r, "tunnels", 0, effects)
        elseif s.kind == "plaque" then
            if s.phase == "plaque" then
                -- WH3 displays a zero modifier as a green diplomatic bonus.
                local effects = {meter("learned", s.count)}
                if s.count > 0 then
                    effects[2] = {"wh2_main_faction_political_diplomacy_mod_technology_lizardmen",
                                  "region_to_faction_own", -10 * s.count}
                end
                region_effect(r, "letters", 0, effects)
            else clear(s,"letters") end
        elseif s.kind == "arrears" then
            if s.moving then clear_old_crossing(s) end
            if not r:has_effect_bundle("ulu_bridge_road") then
                region_effect(r,"bridge_road",0,s.phase=="bridge" and bridge_bonus or toll_penalty)
            end
            if s.phase == "arrears" then region_effect(r,"account",0,{meter("paid",s.count)})
            else clear(s,"account") end
        elseif s.kind == "guardians" then
            statues(s,r)
        elseif s.kind == "zoo" then
            show_risk(s, r)
        elseif s.phase=="rest" then
            regiment(s, true, "caskguard")
        elseif s.kind=="cairn" then
            third.cairn(s,r)
        end
    end
    local function scout(s,r)
        each(r:characters_in_region(),function(c)
            if cm:char_is_general_with_army(c) and c:faction():at_war_with(cm:get_faction(s.owner)) then
                cm:make_character_seen_in_shroud(cm:char_lookup_str(c),s.owner,1)
            end
        end)
    end
    local function lookout(s,r)
        scout(s,r)
        each(r:adjacent_region_list(),function(n) scout(s,n) end)
    end
    function third.arrive(c,r)
        local s,home=current("gyro")
        if not s or not cm:char_is_general_with_army(c) then return end
        if home:name()==r:name() then scout(s,r) return end
        each(home:adjacent_region_list(),function(n) if n:name()==r:name() then scout(s,r) end end)
    end
    function third.recruit(c)
        local s,r=current("loft")
        if s and cm:char_is_agent(c) and c:faction():name()==s.owner and c:has_region()
            and c:region():province_name()==r:province_name() then gift(c,"ulu_bird") end
    end
    local function inventory(r)
        local buildings={}
        each(r:slot_list(),function(slot)
            if slot:has_building() then
                local b=slot:building()
                buildings[b:name()]=(buildings[b:name()] or 0)+b:percent_health()
            end
        end)
        return buildings
    end
    function third.start(s,r)
        if s.kind=="gyro" then s.buildings=inventory(r) lookout(s,r) end
        if s.kind=="brood" then third.init_brood(s, r, true) end
        third.sync(s,r)
    end
    function third.remove(s)
        if s.kind == "brood" then third.clear_siege(s) end
        if s.kind == "guardians" then cm:remove_callback(siege_watch) end
        if s.kind == "zoo" then
            cm:remove_callback(watch)
            last_risk = nil
        end
        if s.phase == "rest" then regiment(s, false, "caskguard") end
        if s.phase == "airfield" then regiment(s, false, "bellringers") end
        if s.moving then clear_old_crossing(s) end
        for _,b in ipairs(bundles[s.kind] or {}) do clear(s,b) end
        if s.kind=="cairn" then
            third.withdraw(s)
            if state().hunts then state().hunts.cairn=nil end
        end
        third.refresh_ui()
    end
    local function repair(s,r)
        if s.phase ~= "gyro" or changing[s.key] then return end
        s.repaired = true
        aviation(s, r)
    end
    local function benefit(s,r,c)
        return c and not c:is_null_interface() and cm:char_is_general_with_army(c)
            and c:faction():name()==s.owner and c:has_region() and c:region():name()==r:name()
    end
    function third.finish(f)
        if not f:is_human() then return end
        third.brood_growth(f)
        local s,r=current("guardians")
        if s and s.owner==f:name() then statues(s,r,true) end
        for _,key in ipairs({"cask","gyro"}) do
            local site,region=current(key)
            if site and site.owner==f:name() and site.phase==key then
                local visitor
                each(f:character_list(),function(c)
                    if not benefit(site,region,c) then return end
                    local valid=key=="cask"
                    if not valid then
                        each(c:military_force():unit_list(),function(u)
                            if u:is_unit_in_set("all_land_artillery") then valid=true end
                        end)
                    end
                    if valid and (not visitor or visitor:command_queue_index()>c:command_queue_index()) then visitor=c end
                end)
                if visitor then
                    if key=="gyro" then repair(site,region)
                    elseif not site.request then
                        site.visitor=visitor:command_queue_index()
                        site.request="cask"
                    end
                end
            end
        end
    end
    local function strike(force,amount)
        each(force:unit_list(),function(u)
            local n=u:percentage_proportion_of_full_strength()
            -- Leave the final model alive. Campaign HP is quantised by model count.
            if n>0 then cm:set_unit_hp_to_unary_of_maximum(u,math.max(1,n-amount)/100) end
        end)
    end
    local function release(s,r,lord,starting)
        if not lord or lord:is_null_interface() or not lord:has_military_force()
            or not lord:faction():at_war_with(r:owning_faction()) then return end
        if s.siege and (not starting or s.besieger == lord:command_queue_index()) then return end
        third.watch_siege(s, lord)
        if s.count==0 then return end
        local n=s.count
        third.spend(s,n)
        strike(lord:military_force(),n*8)
        third.sync(s,r)
        incident(r, n == 1 and "loose" or n == 2 and "loose_two" or "loose_three")
    end
    local function birds(r)
        local g=r:garrison_residence()
        if not g:is_under_siege() then return end
        local c=g:besieging_character()
        if c:is_null_interface() or not c:has_military_force() then return end
        if cm:model():random_percent(80) then strike(c:military_force(),10)
        else
            local b=r:settlement():primary_slot():building()
            cm:instant_set_building_health_percent(r:name(),b:name(),math.max(0,b:percent_health()-25))
            incident(r,"misfire")
        end
    end
    function third.pending(pb)
        if not pb:has_contested_garrison() then return end
        local region=pb:region_data():region()
        if not region or region:is_null_interface() then return end
        local s,r=current("brood")
        if s and pb:has_attacker() and region:name()==s.key
            and cm:pending_battle_cache_faction_is_defender(s.owner) then release(s,r,pb:attacker()) end
        s,r=current("guardians")
        if s and region:name()==s.key then
            statues(s,r,cm:pending_battle_cache_faction_is_defender(s.owner))
        end
    end
    local function food(s,r)
        if s.phase=="regulars" and third.vacancies(s)<=0 then return end
        local hungry=false
        each(r:characters_in_region(),function(c)
            if benefit(s,r,c) and not hungry then
                each(c:military_force():unit_list(),function(u)
                    if u:percentage_proportion_of_full_strength()<100 then hungry=true end
                end)
            end
        end)
        if not hungry then return end
        if s.count<2 then s.count=s.count+1
        elseif s.phase=="kitchen" then
            if not transform(s,"regulars") then return end
            s.count=0
            incident(r,"feast")
        else
            s.stock=(s.stock or 0)+1
            s.count=0
            incident(r,"dinner")
        end
    end
    local function priest(s)
        if s.priest then return end
        local x,y=cm:find_valid_spawn_location_for_character_from_settlement(s.owner,s.key,false,true,9)
        if not x or x<0 then return end
        local c=cm:create_agent(s.owner,"wizard","wh2_main_lzd_skink_priest_heavens",x,y,true)
        if c and not c:is_null_interface() then s.priest=true end
    end
    local function exists(force)
        local mf=cm:get_military_force_by_cqi(force)
        if mf and not mf:is_null_interface() and mf:unit_list():num_items()>0 then return mf end
    end
    third.alive=exists
    local finish_hunt
    function third.begin(f,turn)
        if not f:is_human() then return end
        local d=state()
        for kind,job in pairs(d.hunts or {}) do
            if job.owner==f:name() and not exists(job.force) then
                -- Disbanded and scripted removals have no winning Lord.
                -- Retry a failed oath replacement with the original victor.
                finish_hunt(kind,job,job.victor)
            end
        end
        for k,t in pairs(d.flight or {}) do if t+recent<turn then d.flight[k]=nil end end
        -- The foreign building's flat GDP goes to the minor cult. Credit
        -- the settlement owner directly, including on a decision turn.
        for _,kind in ipairs({"cask","zoo"}) do
            local site=current(kind)
            if site and site.owner==f:name() and site.started<turn and site.paid_turn~=turn then
                site.paid_turn=turn
                cm:treasury_mod(site.owner, third.receipts[kind])
            end
        end
        local s,r=current("cask")
        if s and s.owner==f:name() and s.request=="cask" and not benefit(s,r,cm:get_character_by_cqi(s.visitor)) then
            s.request,s.visitor,s.pending=nil,nil,nil
        end
    end
    -- Use only inactive quest factions. Keep the target force ID after a
    -- breakout, since the settlement may already house another location.
    local raids={
        cairn={{"wh2_dlc17_bst_beastmen_qb6","wh2_dlc17_bst_beastmen_qb7","wh_dlc03_bst_beastmen_qb2"},
            "wh_dlc03_bst_beastlord", {"wh2_dlc17_bst_mon_ghorgon_0",1},
            {"wh_dlc03_bst_inf_minotaurs_0",2},{"wh_dlc03_bst_inf_gor_herd_0",6}},
        zoo={{"wh3_dlc26_def_dark_elves_invasion","wh2_main_def_dark_elves_qb1","wh2_main_def_dark_elves_qb2"},
            "wh2_dlc14_def_high_beastmaster",{"wh2_dlc10_def_mon_feral_manticore_0",1},
            {"wh2_main_def_mon_war_hydra",1},{"wh2_main_lzd_mon_carnosaur_0",1},{"wh2_main_def_inf_dreadspears_0",4}},
        plaque={{"wh3_dlc24_lzd_lizardmen_invasion","wh2_main_lzd_lizardmen_qb1","wh2_main_lzd_lizardmen_qb2"},
            "wh2_main_lzd_saurus_old_blood",{"wh2_main_lzd_inf_saurus_warriors_1",6},
            {"wh2_main_lzd_inf_chameleon_skinks_0",2},{"wh2_main_lzd_mon_stegadon_1",2}}
    }
    raids.burrow={{"wh2_main_skv_skaven_qb3","wh2_main_skv_skaven_qb2","wh2_main_skv_skaven_qb1"},
        "wh2_dlc14_skv_master_assassin",{"wh2_main_skv_inf_gutter_runners_0",6},{"wh2_main_skv_inf_death_runners_0",2}}
    raids.prophet={{"wh_main_chs_chaos_qb1","wh_main_chs_chaos_qb2","wh_main_chs_chaos_qb3"},
        "wh_main_chs_lord",{"wh_main_chs_inf_chosen_0",6},{"wh_main_chs_inf_chaos_warriors_1",4},
        {"wh_main_chs_cav_chaos_knights_0",4},{"wh_main_chs_mon_chaos_spawn",2},
        {"wh_main_chs_art_hellcannon",2},{"wh_dlc01_chs_mon_dragon_ogre_shaggoth",1}}
    raids.field={{"wh_main_vmp_vampire_counts_qb1","wh_main_vmp_vampire_counts_qb2","wh_main_vmp_vampire_counts_qb3"},
        "wh_main_vmp_master_necromancer",{"wh_main_vmp_inf_grave_guard_0",4},
        {"wh_main_vmp_inf_zombie",8},{"wh_main_vmp_cav_black_knights_0",2}}
    raids.muster={raids.field[1],"wh_main_vmp_master_necromancer",{"wh_main_vmp_inf_grave_guard_0",3},
        {"wh_main_vmp_inf_skeleton_warriors_0",4},{"wh_main_vmp_cav_black_knights_0",1}}
    raids.renderers={{"wh_main_grn_greenskins_qb1","wh_main_grn_greenskins_qb2","wh_main_grn_greenskins_qb3"},
        "wh_main_grn_orc_warboss",{"wh_main_grn_mon_trolls",4},{"wh2_dlc15_grn_mon_river_trolls_0",3},
        {"wh2_dlc15_grn_mon_stone_trolls_0",3}}
    raids.runaway={{"wh_main_chs_chaos_qb2","wh_main_chs_chaos_qb3","wh_main_chs_chaos_qb1"},
        "wh_main_chs_lord",{"wh_main_chs_art_hellcannon",3},{"wh_main_chs_inf_chaos_marauders_0",6}}
    raids.blackgrail={{"wh_main_brt_bretonnia_qb1","wh_main_brt_bretonnia_qb2","wh_main_brt_bretonnia_qb3"},
        "wh_main_brt_lord",{"ulu_black_grail_knight",1}}
    local function deploy(s,r)
        if s.launching==cm:turn_number() or s.deployed then return end
        local spec,host=raids[s.kind]
        for _,key in ipairs(spec[1]) do
            local candidate=cm:get_faction(key)
            if candidate and not candidate:is_null_interface() and candidate:is_dead() then host=candidate break end
        end
        if not host then return end
        local x,y=cm:find_valid_spawn_location_for_character_from_settlement(host:name(),s.key,false,true,10)
        if not x or x<0 then return end
        local troops={}
        for i=3,#spec do for _=1,spec[i][2] do troops[#troops+1]=spec[i][1] end end
        s.launching=cm:turn_number()
        cm:create_force_with_general(host:name(),table.concat(troops,","),s.key,x,y,"general",spec[2],
            "","","","",true,function(id)
                s.launching=nil
                local c=cm:get_character_by_cqi(id)
                if not c or c:is_null_interface() or not c:has_military_force() then return end
                local site=active(s)
                if s.kind=="muster" and (s.phase~="muster" or s.arrears~=2) then site=nil end
                if site and not host:at_war_with(site:owning_faction()) then
                    cm:force_declare_war(host:name(),s.owner,false,false)
                end
                if not site or s.deployed or not host:at_war_with(site:owning_faction())
                    or (s.kind=="blackgrail" and not transform(s,"challenge_road"))
                    or ((s.kind=="zoo" or s.kind=="field" or s.kind=="burrow" or s.kind=="runaway" or s.kind=="muster") and not close(s)) or (s.kind=="plaque" and not transform(s,"study")) then
                    cm:kill_character(cm:char_lookup_str(c),true,true)
                    return
                end
                if s.kind=="prophet" then
                    cm:add_agent_experience(cm:char_lookup_str(c), math.max(0,30-c:rank()), true)
                    s.invader=host:name()
                end
                s.deployed,s.must_spawn=true,nil
                local d=state()
                local raid={leader=id,force=c:military_force():command_queue_index(),target=s.key,enemy=s.owner,host=host:name()}
                d.raids=d.raids or {}
                d.raids[host:name()]=raid
                if s.kind=="muster" then
                    -- Deserters are a settlement attack, with no hunt or bounty.
                    order_attack(host,raid)
                    return
                elseif s.kind~="plaque" then
                    d.hunts=d.hunts or {}
                    d.hunts[s.kind]={force=raid.force,owner=s.owner,host=host:name(),region=s.key}
                    if sixth.raids[s.kind] then incident(site,sixth.raids[s.kind])
                    elseif s.kind=="burrow" then incident(site,"breach")
                    elseif s.kind=="field" then incident(site,"rising")
                    elseif s.kind~="prophet" then incident(site,s.kind=="zoo" and "escape" or "quarry") end
                else third.sync(s,site) end
                if s.kind=="prophet" then
                    -- Only the normal AI phase accepts a scripted settlement
                    -- attack reliably. Prevent independent retargeting first.
                    raid.doom=true
                    cm:cai_disable_movement_for_character(cm:char_lookup_str(c))
                else order_attack(host,raid) end
            end,true)
    end

    fourth.deploy=deploy
    third.choices={
        cask=function(s,r,first)
            if first then
                local c=cm:get_character_by_cqi(s.visitor)
                if not benefit(s,r,c) or not close(s) then return false end
                gift(c,"ulu_toast")
            else
                if not transform(s,"rest") then return false end
                third.sync(s,r)
            end
            return true
        end,
        arrears=function(s,r,first)
            if not transform(s,first and "tollhouse" or "bridge") then return false end
            if not first then
                clear(s,"bridge_road")
                cm:treasury_mod(s.owner,4000)
            end
            third.sync(s,r)
            return true
        end,
        plaque=function(s,r,first)
            if first then
                if not transform(s,"embassy") then return false end
                third.sync(s,r)
                priest(s)
            else
                s.must_spawn=true
                deploy(s,r)
            end
            return true
        end
    }
    function third.tick(s,r,turn)
        if not bundles[s.kind] then return end
        if s.must_spawn then deploy(s,r) return end
        if s.phase=="arrears" then
            if not third.contact(r:owning_faction()) then
                if close(s) then cm:treasury_mod(s.owner,s.count) incident(r,"receipt") end
                return
            end
            local take=math.min(2000-s.count,math.max(0,math.floor(r:gdp()*0.4+0.5)))
            if take>0 then cm:treasury_mod(s.owner,-take) s.count=s.count+take end
            if s.count>=2000 then offer(s,r,"arrears") end
        elseif s.phase=="embassy" then priest(s)
        elseif s.phase=="loft" then birds(r)
        elseif s.phase=="zoo" then
            local chance=risk(r)
            if chance>0 and cm:model():random_percent(chance) then
                s.must_spawn=true
                deploy(s,r)
                return
            end
        elseif s.kind=="kitchen" then food(s,r)
        elseif s.kind=="gyro" then
            lookout(s,r)
            if s.phase=="gyro" then
                local list=inventory(r)
                if s.buildings then
                    for key,health in pairs(list) do
                        if health > (s.buildings[key] or 0) then s.repaired = true break end
                    end
                end
                s.buildings = list
            end
        elseif s.kind=="brood" then
            if s.siege and not r:garrison_residence():is_under_siege() then third.clear_siege(s) end
        end
        if state().sites[s.key]==s then third.sync(s,r) end
    end

    local function history(faction,force,units,region,turn)
        if not faction or faction:subculture()~=third.dwf then return end
        local d=state()
        for _,row in ipairs(units) do
            -- WH3's four-argument string.find failed on the cached keys in
            -- live combat. Match the unit family on the cached key instead.
            local key=row.unit_key
            if key:match("_veh_gyrocopter_") or key == third.bellringers then
                d.flight=d.flight or {}
                d.flight[region:name()]=turn
            elseif key:match("_inf_slayers") or key:match("_inf_giant_slayers")
                or key:match("_inf_dragonback_slayers") or key:match("_inf_slayer_pirates")
                or key:match("_inf_doomseekers") then
                -- Destroyed armies can be in the process of being removed
                -- during BattleCompleted. Only inspect the surviving roster.
                local alive=false
                if not faction:is_dead() then
                    each(faction:military_force_list(),function(army)
                        if army:command_queue_index()==force then
                            each(army:unit_list(),function(u)
                                if u:command_queue_index()==row.unit_cqi and u:percentage_proportion_of_full_strength()>0 then alive=true end
                            end)
                        end
                    end)
                end
                if not alive then third.record_loss(region) end
            end
        end
    end
    finish_hunt=function(kind,hunt,cqi)
        local hunts=state().hunts
        if not hunts or hunts[kind]~=hunt or exists(hunt.force) then return end
        hunts[kind]=nil
        if sixth.raids[kind] then return sixth.victory(kind,hunt,cqi) end
        if kind=="burrow" then fifth.victory(hunt,cqi) return end
        if kind=="field" or kind=="prophet" then
            if not fourth.victory(kind,hunt,cqi) then hunts[kind]=hunt end
            return
        end
        if not cqi then return end
        local c=cm:get_character_by_cqi(cqi)
        if not c or c:is_null_interface() or c:faction():name()~=hunt.owner then return end
        if kind=="cairn" then
            local s,r=current("cairn")
            if not s or s.owner~=hunt.owner or s.key~=hunt.region then return end
            if not transform(s,"oath") then
                hunt.victor=cqi
                hunts[kind]=hunt
                return
            end
            third.sync(s,r)
            gift(c,"ulu_hunter")
            incident(r,"oath")
        else
            gift(c,"ulu_tamer")
            local r=cm:get_region(hunt.region)
            if not r:is_abandoned() and r:owning_faction():name()==hunt.owner then incident(r,"tamer") end
        end
    end
    function third.battle(pb,r,turn)
        local d=state()
        if not pb:attacker_won() and not pb:defender_won() then return end
        local winners,targets={},{}
        for _,side in ipairs({"attacker","defender"}) do
            local victory=(side=="attacker")==pb:attacker_won()
            for i=1,cm["pending_battle_cache_num_"..side.."s"](cm) do
                local id,force,name=cm["pending_battle_cache_get_"..side](cm,i)
                if victory then winners[name]=winners[name] or id
                elseif force then targets[force]=name end
                if force and cm["pending_battle_cache_get_"..side.."_units"] then
                    local units=cm["pending_battle_cache_get_"..side.."_units"](cm,i)
                    history(cm:get_faction(name),force,units,r,turn)
                end
            end
        end
        fourth.battle(pb,r,turn,winners,targets)
        fifth.battle(pb,r,winners,targets)
        for key,job in pairs(d.hunts or {}) do
            if targets[job.force]==job.host then
                local kind,hunt=key,job
                hunt.victor=winners[hunt.owner]
                cm:callback(function()
                    if exists(hunt.force) then hunt.victor=nil
                    else finish_hunt(kind,hunt,hunt.victor) end
                end,0.5)
            end
        end
        local s,home=current("cairn")
        if s and not s.deployed and winners[s.owner] and home:province_name()==r:province_name() then
            s.must_spawn=true
            deploy(s,home)
        end
        s=current("guardians")
        if s and s.key==r:name() and not s.awake and pb:defender_won()
            and cm:pending_battle_cache_faction_is_defender(s.owner) and pb:has_contested_garrison()
            and r:settlement():is_walled_settlement() then
            s.awake=true
            statues(s,r,true)
            incident(r,"woken")
        end
    end
    function third.listen(listen)
        third.brood_listeners(listen)
        listen("ResearchCompleted",true,function(ctx)
            local s,r=current("plaque")
            if not s or s.phase~="plaque" or s.owner~=ctx:faction():name() or s.count>=3 then return end
            local tech=ctx:technology()
            s.finished=s.finished or {}
            if s.finished[tech] then return end
            s.finished[tech]=true
            s.count=s.count+1
            third.sync(s,r)
            if s.count==3 then offer(s,r,"plaque") end
        end)
        listen("BuildingDemolished",true,function(ctx)
            if not current("cairn") and not current("guardians") then return end
            local key=ctx:garrison_residence():region():name()
            cm:callback(function()
                third.refresh_cairn(cm:get_region(key))
                local s,r=current("guardians")
                if s and s.key==key then statues(s,r) end
            end,0.1)
        end)
        listen("BuildingCompleted",true,function(ctx)
            local r=ctx:building():region()
            third.refresh_cairn(r)
            local s=state().sites[r:name()]
            if not s or not active(s) then return end
            if s.phase=="gyro" then repair(s,r)
            elseif s.kind=="guardians" then statues(s,r) end
        end)
        listen("CharacterBesiegesSettlement",true,function(ctx)
            local s,r=current("brood")
            if s and s.key==ctx:region():name() then release(s,r,ctx:character(),true) end
        end)
        listen("CharacterSackedSettlement",true,function(ctx)
            local s=current("loft")
            if s and s.key==ctx:garrison_residence():region():name() then close(s) end
        end)
        third.hiring(listen)
    end
end
