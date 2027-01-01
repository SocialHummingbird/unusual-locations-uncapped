-- Locations 11–20 use the existing CA discovery list and the same saved site records.
do
    local emp, brt, ksl = "wh_main_sc_emp_empire", "wh_main_sc_brt_bretonnia", "wh3_main_sc_ksl_kislev"
    local dwf, hef, wef = "wh_main_sc_dwf_dwarfs", "wh2_main_sc_hef_high_elves", "wh_dlc05_sc_wef_wood_elves"
    local cth, lzd = "wh3_main_sc_cth_cathay", "wh2_main_sc_lzd_lizardmen"
    local skv, vmp, cst = "wh2_main_sc_skv_skaven", "wh_main_sc_vmp_vampire_counts", "wh2_dlc11_sc_cst_vampire_coast"
    local function set(...)
        local t = {}
        for _, key in ipairs({...}) do t[key] = true end
        return t
    end
    allowed.garden = set(emp, brt, ksl, vmp)
    allowed.sotek = set(lzd, hef, emp, brt)
    allowed.workshop = set(emp, brt, ksl, dwf, cth)
    allowed.manann = set(emp, brt, ksl, hef)
    allowed.dancers = set(emp, brt, ksl, dwf, wef, hef)
    local function in_area(r, area)
        return r:is_contained_in_region_group("cai_region_hint_area_" .. area)
    end
    local function nearby(r, matches)
        if matches(r) then return true end
        local list = r:adjacent_region_list()
        for i = 0, list:num_items()-1 do
            if matches(list:item_at(i)) then return true end
        end
        return false
    end
    local function same_or_adjacent(a, b)
        if a:province_name() == b:province_name() then return true end
        local list = a:province():adjacent_provinces()
        for i = 0, list:num_items()-1 do
            if list:item_at(i):key() == b:province_name() then return true end
        end
        return false
    end
    local function present(r)
        local list = r:characters_in_region()
        for i = 0, list:num_items()-1 do
            local c = list:item_at(i)
            if cm:char_is_general_with_army(c) and c:faction():name() == r:owning_faction():name() then return true end
        end
        return false
    end
    -- IE has named pass provinces but no crossing flag on the region interface.
    local crossings = set("fort_bergbres", "mountain_pass", "bamboo_crossing", "bridge_of_heaven",
        "altdorf", "grunburg", "kemperbad", "wurtbad", "ubersreik", "talabheim",
        "bechafen", "nuln", "marienburg", "krugenheim", "kappelburg", "praag", "kislev")
    local function recent_visit(history, key)
        local t = history and history[key]
        return t and cm:turn_number() - t <= recent
    end
    batch.conditions = {
        pits = function(r) return r:owning_faction():subculture() == skv or corruption(r, "skaven") >= 20 end,
        caps = function(r) return r:settlement():get_climate() == "climate_mountain" or in_area(r, "badlands") end,
        roost = function(r)
            return r:is_province_capital() and (in_area(r, "cathay") or recent_visit(state().visits, r:name()))
        end,
        garden = function(r)
            local p = r:province_name()
            return heartlands(r) or p == "wh3_main_combi_province_the_wasteland" or p:match("_sylvania$") ~= nil
        end,
        sotek = function(r)
            local f = r:owning_faction():name()
            return (in_area(r, "lustria") or in_area(r, "southlands"))
                and recent_visit(state().skaven, f .. "/" .. r:province_name())
        end,
        workshop = function(r)
            local slot, f = r:settlement():primary_slot(), r:owning_faction()
            if not slot:has_building() or slot:building():building_level() < 3 then return false end
            if f:subculture() == dwf then return true end
            local list = cm:model():world():faction_list()
            for i = 0, list:num_items()-1 do
                local other = list:item_at(i)
                if other:subculture() == dwf and not other:is_dead() and f:trade_agreement_with(other) then return true end
            end
            return false
        end,
        akshina = function(r)
            return r:is_province_capital() and nearby(r, function(a) return in_area(a, "kislev") end)
        end,
        dragon = function(r)
            return (r:province_name():match("_pass$") or crossings[r:name():gsub("^wh3_main_combi_region_", "")])
                and present(r)
        end,
        dancers = function(r)
            return nearby(r, function(a) return a:settlement():get_climate() == "climate_magicforest" end)
        end
    }

    -- A single natural discovery of each type. Lookups also reject a stale or transferred slot.
    local function current(kind)
        local entry = catalogue[kind]
        local s = entry and state().sites[entry.saved_data.region_key]
        if s and s.kind == kind and not changing[s.key] then
            local home = active(s)
            if home then return s, home end
        end
    end
    batch.current = current
    local function province_site(kind, region, faction)
        local s, home = current(kind)
        if s and (not faction or s.owner == faction:name()) and home:province_name() == region:province_name() then
            return s
        end
    end
    local function for_lords(f, fn)
        each(f:military_force_list(), function(force)
            if force:has_general() then fn(force:general_character()) end
        end)
    end
    -- Location-specific regiments leave stock and replacement time to the game.
    local function pool_entry(faction, key)
        local unit
        each(faction:mercenary_pool():mercenary_pool_units(), function(a)
            if a:unit_record():key() == key then unit = a end
        end)
        return unit
    end
    batch.pool_entry = pool_entry
    local function retire(faction, key, foreign)
        local u = pool_entry(faction, key)
        if u then cm:set_mercenary_pool_unit_scripted_capacity_bonus(u, foreign and -1 or 0, "ulu_pits") end
    end
    local function register_prize(s, faction, upgrading)
        if s.locksmith then return end
        -- Old saves either created a standalone Thing-Thing pool or added one
        -- scripted slot to an existing pool. Leave all fielded units untouched.
        if upgrading then retire(faction, legacy_prize, s.foreign) end
        local unit = pool_entry(faction, prize_unit)
        if unit then
            cm:set_mercenary_pool_unit_scripted_capacity_bonus(unit, 0, "ulu_pits")
        else
            cm:add_unit_to_faction_mercenary_pool(faction, prize_unit, "wh_dlc04_emp_units_of_renown_pool",
                1, 100, 1, 0.1, "", "", "", true, prize_unit)
        end
        -- A unit-record modifier survives transfers between armies and demolition.
        -- It changes the healing ceiling only for this regiment.
        local grafts = cm:create_new_custom_effect_bundle("ulu_grafts")
        grafts:set_duration(0)
        grafts:add_effect("ulu_lock_rank", "faction_to_faction_own", 9)
        grafts:add_effect("ulu_grafts", "faction_to_force_own", -30)
        cm:apply_custom_effect_bundle_to_faction(grafts, faction)
        s.foreign, s.locksmith = nil, true
    end
    batch.upgrade_pits = register_prize
    local function sacrifice(s, region)
        if s.count < 4 then
            local n = s.count + 1
            if n == 1 or transform(s, "sotek" .. n) then s.count = n end
        end
        local home = region:province_name()
        cm:change_corruption_in_province_by(home, "wh3_main_corruption_skaven", -30, "events")
        -- The third sacrifice already reaches the neighbours, even when the Pit is clean.
        if s.count < 3 then return end
        local seen = {[home] = true}
        each(region:province():adjacent_provinces(), function(province)
            local key = province:key()
            if not seen[key] then
                seen[key] = true
                cm:change_corruption_in_province_by(key, "wh3_main_corruption_skaven", -20, "events")
            end
        end)
    end
    local function reveal(s, region, lord)
        if s.phase == "akshina" and lord:faction():name() ~= s.owner then return end
        local culture = s.phase == "roost" and cth or ksl
        each(cm:model():world():faction_list(), function(other)
            if other:subculture() == culture and not other:is_dead() and other:name() ~= lord:faction():name() then
                cm:make_character_seen_in_shroud(cm:char_lookup_str(lord), other:name(), 1)
            end
        end)
    end
    local function show_armies(s, region)
        each(region:characters_in_region(), function(c)
            if cm:char_is_general_with_army(c) then reveal(s, region, c) end
        end)
    end
    function batch.crow_chance(f, targets)
        -- The tooltip only needs the count. The turn roll must sample the whole
        -- territory even when the first eight Heroes have already capped the chance.
        local regions, seen, count = f:region_list(), {}, 0
        for i = 0, regions:num_items()-1 do
            local home = regions:item_at(i)
            local characters = home:characters_in_region()
            for j = 0, characters:num_items()-1 do
                local c = characters:item_at(j)
                if cm:char_is_agent(c) and not c:is_wounded() and f:at_war_with(c:faction()) then
                    local id = c:command_queue_index()
                    if not seen[id] then
                        seen[id], count = true, count + 1
                        if targets then
                            targets[count] = {hero=c, region=home}
                        elseif count == 8 then
                            return 10
                        end
                    end
                end
            end
        end
        return count == 0 and 0 or math.min(10, 2 + count)
    end
    local function crowmen(r)
        local f, targets = r:owning_faction(), {}
        local chance = batch.crow_chance(f, targets)
        if chance == 0 or not cm:model():random_percent(chance) then return end
        local target = targets[cm:random_number(#targets)]
        local hero, home = target.hero, target.region
        local immortal = hero:character_details():is_immortal()
        local id, enemy = hero:command_queue_index(), hero:faction():command_queue_index()
        -- Capture the names before death or convalescence retires the character.
        -- The event feed reads its text again on hover, including after loading.
        local character = cco("CcoCampaignCharacter", id)
        local settlement = cco("CcoCampaignSettlement", home:settlement():cqi())
        local event = immortal and "ulu_feather_wounded" or "ulu_feather"
        local key = event .. "_" .. enemy
        local result = common.get_localised_string(immortal and "ulu_feather_wounded" or "ulu_feather_killed")
        local data = state()
        data.feathers = data.feathers or {}
        data.feathers[key] = string.format(result, character:Call("Name"),
            character:Call("CharacterTypeName"), settlement:Call("Name"))
        common.set_context_value(key, data.feathers[key])
        if immortal then
            cm:wound_character(cm:char_lookup_str(hero), 5)
        else
            cm:kill_character(id, false)
        end
        cm:trigger_incident_with_targets(f:command_queue_index(), event, enemy, 0, 0, 0, home:cqi(), 0)
    end
    local function safe_house(s, r)
        local f = r:owning_faction()
        local function expose(a)
            each(a:characters_in_region(), function(c)
                if cm:char_is_general_with_army(c) and f:at_war_with(c:faction()) and c:is_ambushing() then
                    cm:force_character_force_into_stance(cm:char_lookup_str(c), "MILITARY_FORCE_ACTIVE_STANCE_TYPE_DEFAULT")
                    cm:make_character_seen_in_shroud(cm:char_lookup_str(c), s.owner, 1)
                end
            end)
        end
        expose(r)
        each(r:adjacent_region_list(), expose)
        local trait = "wh3_trait_assassins_training"
        for_lords(f, function(c)
            if cm:char_is_general_with_army(c) and c:has_region() and c:region():province_name() == r:province_name()
                and not c:has_trait(trait) and cm:model():random_percent(c:in_settlement() and town_chance or field_chance) then
                cm:force_add_trait(cm:char_lookup_str(c), trait, true, 1)
            end
        end)
    end

    function batch.sheltered(lord)
        local s, home = current("manann")
        if not s or lord:faction():name() ~= s.owner or not lord:is_at_sea() then return false end
        -- Deep water can have a named sea tile even when has_sea_region() is false.
        local tile = lord:region_data()
        if tile:is_null_interface() or not tile:is_sea() then return false end
        local sea = tile:key()
        local coast = waters[home:province_name()]
        return coast and coast[sea] or s.sea == sea
    end
    local dynamic = set("caps", "garden", "dancers", "manann", "dragon", "workshop")
    local function toggle(lord, key, effects, replace)
        local force = lord:military_force()
        local applied = force:has_effect_bundle("ulu_" .. key)
        if effects and (replace or not applied) then
            force_effect(lord, key, 0, effects)
        elseif applied and not effects then
            cm:remove_effect_bundle_from_force("ulu_" .. key, force:command_queue_index())
        end
    end
    -- The selection is local UI state. Never issue a faction-wide campaign
    -- restriction when the player selects an army in a sealed region.
    local selected, locked, previous_tooltip
    local seal_text = "The priests of Morr have sealed the graves in this region."
    local function raise_button(id)
        return find_uicomponent(core:get_ui_root(), "hud_center", "button_group_army",
            "button_mercenary_recruit_" .. id)
    end
    local function release_button()
        if not locked then return end
        local button = raise_button(locked)
        if button then
            button:SetDisabled(false)
            if button:GetTooltipText() == seal_text then button:SetTooltipText(previous_tooltip, true) end
        end
        locked, previous_tooltip = nil, nil
    end
    local function update_button()
        local c = selected and cm:get_character_by_cqi(selected)
        if not c or c:is_null_interface() or not cm:char_is_general_with_army(c)
            or not c:military_force():has_effect_bundle("ulu_morr") then
            release_button()
            return
        end
        local id = c:faction():subculture() == vmp and "wh3_dlc29_vampire_counts_raise_dead" or "raise_dead"
        if locked and locked ~= id then release_button() end
        local button = raise_button(id)
        if button and (locked or not button:IsDisabled()) then
            if not locked then locked, previous_tooltip = id, button:GetTooltipText() end
            button:SetDisabled(true)
            button:SetTooltipText(seal_text, true)
        end
    end
    function batch.refresh(lord, replace)
        if not state().second_effects then return end
        local r = lord:has_region() and lord:region()
        local site = r and state().sites[r:name()]
        if site and not active(site) then site = nil end
        local own = site and site.owner == lord:faction():name()
        local caps = r and province_site("caps", r)
        local wind = caps and (caps.phase == "growers" and 40 or caps.phase == "caps" and 20)
        toggle(lord, "madcaps", wind and {
            {"wh3_main_effect_winds_of_magic_pool_cap", wind},
            {"wh_main_effect_character_stat_miscast", wind, "force_to_character_own"}}, replace)
        toggle(lord, "dancers", own and site.kind == "dancers" and site.phase ~= "clearing" and {
            {"wh_main_effect_force_army_campaign_ambush_defence_success_chance", 40}})
        toggle(lord, "manann", batch.sheltered(lord) and {
            {"wh3_main_effect_force_army_campaign_attrition_all_immunity_hidden", 1}})
        toggle(lord, "guns", own and site.kind == "workshop" and lord:in_settlement() and {
            {"wh_main_effect_force_stat_ammunition_artillery", 100}})
        local sc = lord:faction():subculture()
        -- Price the four Raise Dead pools out of reach for ordinary AI armies
        -- and any panel already open. This is a fallback, not a hard AI cap.
        toggle(lord, "morr", site and site.phase == "garden" and (sc == vmp or sc == cst) and {{"ulu_sealed", 1000000}})
        if selected and lord:command_queue_index() == selected then cm:callback(update_button, 0.1) end
    end
    -- The resident Lord and the town's own armed citizenry are two different forces.
    local function stores(r, enabled)
        if r:is_abandoned() then return end
        local army = r:garrison_residence():armed_citizenry_army()
        if army:is_null_interface() then return end
        if enabled and not army:has_effect_bundle("ulu_guns") then
            local bundle = cm:create_new_custom_effect_bundle("ulu_guns")
            bundle:set_duration(0)
            bundle:add_effect("wh_main_effect_force_stat_ammunition_artillery", "force_to_force_own", 100)
            cm:apply_custom_effect_bundle_to_force(bundle, army)
        elseif not enabled and army:has_effect_bundle("ulu_guns") then
            cm:remove_effect_bundle_from_force("ulu_guns", army:command_queue_index())
        end
    end
    function batch.defenders()
        local s, r = current("workshop")
        if s then stores(r, true) end
    end
    function batch.sync(s, r)
        -- An enemy of the settlement owner can be neutral to the minor cult.
        -- Calculate hostility from the actual region so that its enemies get the penalty.
        if s.kind == "roost" then
            if state().sites[s.key] == s then
                region_effect(r, "crowmen", 0, {
                    {"wh_main_effect_agent_action_success_chance_enemy_building", "region_to_character_enemy_text", -40}})
            else
                cm:remove_effect_bundle_from_region("ulu_crowmen", s.key)
            end
            return
        end
        if not dynamic[s.kind] then return end
        state().field_effects, state().second_effects = true, true
        if s.kind == "workshop" then stores(r, state().sites[s.key] == s) end
        if s.kind == "manann" then
            for_lords(cm:get_faction(s.owner), function(c) batch.refresh(c) end)
        else
            each(r:province():regions(), function(reg)
                each(reg:characters_in_region(), function(c)
                    if cm:char_is_general_with_army(c) then batch.refresh(c, s.kind == "caps") end
                end)
            end)
        end
    end
    function batch.start(s, r)
        if s.kind == "pits" then register_prize(s, r:owning_faction())
        elseif s.kind == "sotek" then sacrifice(s, r)
        elseif s.kind == "garden" and r:owning_faction():subculture() == vmp then transform(s, "crypt")
        elseif s.kind == "manann" then s.sea = harbour(r)
        elseif s.kind == "akshina" or s.kind == "roost" then
            if s.kind == "roost" then s.crowmen = true end
            show_armies(s, r)
        end
        batch.sync(s, r)
        if s.phase == "caps" and r:development_points() >= 4 then batch.offer(s, r, "caps") end
    end
    local function lift_toll(s)
        for_lords(cm:get_faction(s.owner), function(c) toggle(c, "toll") end)
    end

    local road_effect = {{"wh_main_effect_force_all_campaign_movement_range", 30}}
    function batch.upgrade_temple(s)
        -- Before the split, passage on an army meant it qualified at turn start.
        -- Its current position may have changed. The Burrow's copy is on a region.
        for_lords(cm:get_faction(s.owner), function(c)
            if c:military_force():has_effect_bundle("ulu_passage") then
                toggle(c, "passage")
                toggle(c, "temple_road", road_effect)
            end
        end)
    end

    -- WH3 sets movement before FactionTurnStart and decrements timed effects
    -- before normal orders. Calculate next turn's modifier when the army parks.
    -- It travels with the army until it parks again, even after crossing a border.
    local function movement(s, r, f)
        local temple = s.kind == "manann"
        local key = temple and "temple_road" or "toll"
        local effects = temple and road_effect or {{"wh_main_effect_force_all_campaign_movement_range", -50}}
        for_lords(f, function(c)
            local here = c:has_region() and (temple and c:region():province_name() == r:province_name()
                or c:region():name() == s.key)
            toggle(c, key, here and effects)
        end)
    end
    function batch.remove(s)
        if s.kind == "pits" then
            retire(cm:get_faction(s.owner), s.locksmith and prize_unit or legacy_prize, s.locksmith or s.foreign)
        elseif s.kind == "dragon" then lift_toll(s)
        elseif s.kind == "manann" then
            for_lords(cm:get_faction(s.owner), function(c) toggle(c, "temple_road") end)
        end
        if dynamic[s.kind] or s.kind == "roost" then batch.sync(s, cm:get_region(s.key)) end
    end
    function batch.challenge_left(s)
        -- A decision already offered in an older save keeps its original retry date.
        if s.offered then return 0 end
        return math.max(0, s.started + challenge_wait - cm:turn_number())
    end
    function batch.arrival(s, r, c)
        if not cm:char_is_general_with_army(c) then return end
        if s.phase == "akshina" or s.phase == "roost" then reveal(s, r, c)
        elseif s.phase == "dragon" and not s.host and batch.challenge_left(s) == 0 and c:faction():name() == s.owner then
            batch.offer(s, r, "dragon")
        end
    end
    function batch.caster(c)
        if not current("caps") or not c:has_region() or not c:is_caster() then return end
        local s = province_site("caps", c:region(), c:faction())
        if s and s.phase == "growers" and not c:has_trait("ulu_mad_cap_taste") then
            cm:force_add_trait(cm:char_lookup_str(c), "ulu_mad_cap_taste", true, 1)
        end
    end
    function batch.trained(context)
        if not current("workshop") then return end
        local unit = context:unit()
        if not unit:has_force_commander() then return end
        local lord = unit:force_commander()
        if not lord:has_region() then return end
        local r, f = lord:region(), lord:faction()
        local w = province_site("workshop", r, f)
        if w and unit:is_unit_in_set("all_land_artillery") then
            w.work = cm:turn_number()
            if not w.pending then w.request = nil end
        end
    end

    function batch.tick(s, r, turn)
        local f = r:owning_faction()
        if s.phase == "caps" and r:development_points() >= 4 then batch.offer(s, r, "caps")
        elseif s.phase == "roost" then show_armies(s, r) crowmen(r)
        elseif s.phase == "crypt" then
            local pool = cm:get_or_create_faction_province_persistent_pooled_resource_manager(f, r:province())
            cm:pooled_resource_factor_transaction(pool:resource("wh3_dlc29_vmp_corpses"), "vmp_provincial_actions", 100)
        elseif s.phase == "workshop" and turn - (s.work or s.started) >= idle_limit then
            -- Recruitment completes during turn start. Allow the final UnitTrained callback to arrive.
            cm:callback(function()
                if active(s) and s.phase == "workshop" and turn - (s.work or s.started) >= idle_limit then
                    batch.offer(s, r, "workshop")
                end
            end, 0.2)
        elseif s.phase == "akshina" then show_armies(s, r) safe_house(s, r)
        elseif s.phase == "manann" then
            local port = r:settlement()
            if not port:is_port() or not port:port_slot():has_building()
                or port:port_slot():building():percent_health() <= 0 then close(s) return end
            movement(s, r, f)
        elseif s.phase == "dragon" then
            movement(s, r, f)
            if not s.host and batch.challenge_left(s) == 0 and present(r) then batch.offer(s, r, "dragon") end
        end
    end

    function batch.battle(pb, r, turn)
        if not pb:attacker_won() and not pb:defender_won() then return end
        local attackers_win = pb:attacker_won()
        local losses, victors, defeated = 0, {}, {}
        for _, side in ipairs({"attacker", "defender"}) do
            local won = (side == "attacker") == attackers_win
            for i = 1, cm["pending_battle_cache_num_" .. side .. "s"](cm) do
                local _, force, name = cm["pending_battle_cache_get_" .. side](cm, i)
                if won then
                    victors[name] = true
                elseif force and force > 0 and not defeated[force] then
                    defeated[force] = name
                    local faction = cm:get_faction(name)
                    if faction and faction:subculture() == skv then losses = losses + 1 end
                end
            end
        end
        if losses > 0 then
            local data = state()
            data.skaven = data.skaven or {}
            for name in pairs(victors) do data.skaven[name .. "/" .. r:province_name()] = turn end
            local s, home = current("sotek")
            if s and same_or_adjacent(home, r) then
                for i = 1, losses do sacrifice(s, home) end
            end
        end
        local s, home = current("dragon")
        if s and s.phase == "dragon" and s.force and defeated[s.force] == s.host then
            if victors[s.owner] then
                if transform(s, "keep") then lift_toll(s) incident(home, "keep") end
            else
                close(s)
            end
        end
    end

    -- Compare the same units before and after normal attrition. Only top up a
    -- shortfall. The creature damage is direct, so stance immunities cannot absorb it.
    local function rampage(s, r, f, settle, damage)
        if not damage and corruption(r, "skaven") < 100 then s.exposed = nil return end
        s.exposed = s.exposed or {}
        for_lords(f, function(c)
            if not c:has_region() or c:in_settlement() or c:is_at_sea() or c:region():province_name() ~= r:province_name() then return end
            local force = c:military_force()
            local key = tostring(force:command_queue_index())
            local before = s.exposed[key]
            if settle and not before then return end
            if not settle then before = {} s.exposed[key] = before end
            each(force:unit_list(), function(unit)
                local id = tostring(unit:command_queue_index())
                local hp = unit:percentage_proportion_of_full_strength()
                if not settle then before[id] = hp
                elseif before[id] then
                    local floor = unit:uses_hitpoints_in_campaign() and 1 or hp * 0.501
                    local loss = math.max(0, before[id] - hp)
                    local target = math.max(floor, hp - ((damage or 2) - loss))
                    -- WH3 rounds to the closest whole model. At 120 models, 98%
                    -- leaves 118 alive. Ask for the next casualty if necessary.
                    local aim, step = target, 0.25
                    while aim < hp and unit:percentage_proportion_of_full_strength() > target + 0.0001 do
                        cm:set_unit_hp_to_unary_of_maximum(unit, aim/100)
                        if aim <= floor then break end
                        aim, step = math.max(floor, aim - step), step*2
                    end
                end
            end)
        end)
    end
    batch.attrition = rampage
    function batch.finish(f)
        for _, kind in ipairs({"dragon", "manann"}) do
            local site, home = current(kind)
            if site and site.phase == kind and site.owner == f:name() then movement(site, home, f) end
        end
        local s, r = current("pits")
        if s then rampage(s, r, f, false) end
        if f:subculture() == cth then
            for_lords(f, function(c)
                if c:military_force():force_type():key() == "CARAVAN" and c:has_region() then
                    local data = state()
                    data.visits = data.visits or {}
                    data.visits[c:region():name()] = cm:turn_number()
                end
            end)
        end
    end
    function batch.round()
        local s, r = current("pits")
        if not s or not s.exposed then return end
        each(cm:model():world():faction_list(), function(f)
            if not f:is_dead() then rampage(s, r, f, true) end
        end)
        s.exposed = nil
    end

    function batch.sack(r)
        local s = state().sites[r:name()]
        if s and (s.phase == "akshina" or s.phase == "roost" or s.phase == "manann") then close(s) end
    end
    function batch.hero_action(context, r)
        if not r or not (context:mission_result_success() or context:mission_result_critial_success()) then return end
        local s = state().sites[r:name()]
        local hero = context:character()
        if s and s.phase == "akshina" and cm:char_is_agent(hero) and r:owning_faction():at_war_with(hero:faction()) then
            close(s)
        end
    end
    function batch.listen(listen)
        listen("CharacterSelected", true, function(context)
            selected = nil
            release_button()
            local c = context:character()
            if c:is_null_interface() or not cm:char_is_general_with_army(c) then return end
            local sc = c:faction():subculture()
            if (sc == vmp or sc == cst) and c:faction():name() == cm:get_local_faction_name(true) then
                selected = c:command_queue_index()
                cm:callback(update_button, 0.1)
            end
        end)
        listen("CharacterDeselected", true, function()
            selected = nil
            release_button()
        end)
        listen("UnitTrained", true, batch.trained)
        listen("EndOfRound", true, batch.round)
        listen("CharacterSackedSettlement", true, function(c) batch.sack(c:garrison_residence():region()) end)
        listen("CharacterGarrisonTargetAction", true, function(c)
            batch.hero_action(c, c:garrison_residence():region())
        end)
        listen("CharacterCharacterTargetAction", true, function(c)
            local target = c:target_character()
            if not target:is_null_interface() and target:has_region() then batch.hero_action(c, target:region()) end
        end)
        -- Reuse the game's own casualty calculation and distribution. Only a
        -- battle fought at an active, living Garden loses its local corpse yield.
        local distribution = vampire_corpses_distribution
        if distribution and distribution.calculate_corpses then
            local calculate = distribution.calculate_corpses
            function distribution:calculate_corpses(...)
                local result = calculate(self, ...)
                local s = current("garden")
                if s and s.phase == "garden" then
                    local r = cm:model():pending_battle():region_data():region()
                    if not r:is_null_interface() and r:name() == s.key then result.total = 0 end
                end
                return result
            end
        end
    end
end
