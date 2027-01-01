-- A single discovery. All four buildings use the original minor cult's
-- saved_data and the same region marker. Never keep a live interface in a save.
do
    local scenarios = {
        chaos  = {"episode_chaos_invasion", "wh3_dlc29_chaos_invasion_episode_foreshadow_1"},
        nagash = {"episode_nagash_endgame", "wh3_dlc29_nagash_endgame_episode_foreshadow_1"},
        skaven = {"episode_skaven_vermintide", "wh3_dlc29_skaven_vermintide_episode_foreshadow_1"}
    }
    local warnings = {}
    for key, row in pairs(scenarios) do warnings[row[2]] = key end

    local function troupe()
        local entry = catalogue.dancers
        local s = entry and state().sites[entry.saved_data.region_key]
        if s and s.kind == "dancers" then return s, active(s) end
    end

    local function waiting(s)
        return s.phase == "clearing" or s.phase == "dancers"
    end

    -- The manager runs on WorldStartRound. An active episode has already
    -- used its opening warning, even if the campaign was saved mid-episode.
    -- Do not use its min-turn/cooldown test to decide whether to show a hint.
    local function available(whose, incoming)
        local m = episodes_manager
        if not m or not m.persistent or not cm:are_endgame_episodes_allowed() then return false end
        local limit = m:number_of_allowed_endgames()
        if not limit or limit <= 0 then return false end
        local used, n = {}, 0
        for name in pairs(m.persistent.finished_episodes or {}) do used[name] = true end
        for _, name in ipairs((m.persistent.active_episodes or {}).end_times or {}) do
            if not incoming or name ~= scenarios[incoming][1] then used[name] = true end
        end
        local seen = (state().loec_warnings or {})[whose] or {}
        local possible = false
        for key, row in pairs(scenarios) do
            if used[row[1]] or seen[key] then
                n = n + 1
            elseif not incoming or key == incoming then
                local e = m.get_episode_table_by_name(row[1])
                if e and not e.episode_disabled and m:is_episode_enabled_from_frontend(e) then possible = true end
            end
        end
        return possible and n < limit
    end

    function dance.warning_possible(s)
        return waiting(s) and available(s.owner)
    end

    local function prepare(s, r)
        if s.phase == "last_dance" and not r:has_effect_bundle("ulu_loec_watch") then
            region_effect(r, "loec_watch", 0, {
                {"wh3_main_effect_building_settlement_initial_supply_points_hidden", "region_to_region_own", 2000},
                {"wh3_main_effect_force_army_campaign_siege_attrition_immunity", "region_to_force_own", -1000}})
        end
        batch.sync(s, r)
    end

    local function announce(s)
        -- WH3 reuses its incident context until the native warning listener
        -- returns. Nesting another incident there repeats the first popup.
        cm:callback(function()
            local r = active(s)
            if r and s.phase == "last_dance" and s.announcement then
                s.announcement = nil
                incident(r, "dance_" .. s.scenario)
            end
        end, 0.2)
    end

    local function warning(context)
        local key, who = warnings[context:dilemma()], context:faction():name()
        if not key or not available(who, key) then return end
        local data = state()
        data.loec_warnings = data.loec_warnings or {}
        data.loec_warnings[who] = data.loec_warnings[who] or {}
        data.loec_warnings[who][key] = cm:turn_number()
        local s, r = troupe()
        if not r or who ~= s.owner or not waiting(s) then return end
        if not transform(s, "last_dance") then return end
        s.scenario, s.due, s.reprise = key, cm:turn_number() + dance.preparation, nil
        prepare(s, r)
        s.announcement = true
        announce(s)
    end

    local function defence(pb, who)
        return cm:pending_battle_cache_faction_is_defender(who)
            and (pb:has_contested_garrison() or pb:siege_battle() or pb:battle_type() == "settlement_standard")
    end

    function dance.depart(s, r, pb)
        if not defence(pb, s.owner) then return end
        local function leave()
            if s.phase ~= "dancers" or not active(s) then return end
            if transform(s, "clearing") then
                s.cleared = cm:turn_number()
                batch.sync(s, r)
                incident(r, "farewell")
            end
        end
        -- Occupation and sacking need not remove the slot at the same moment.
        if pb:attacker_won() then cm:callback(leave, 0.2) else leave() end
    end

    local function return_later(s)
        -- Defer a successful roll until the opening incident queue has run.
        -- A save here carries the successful roll, never a second attempt.
        cm:callback(function()
            local r = active(s)
            if r and s.phase == "clearing" and s.reprise and transform(s, "dancers") then
                s.reprise, s.cleared = nil, nil
                batch.sync(s, r)
                incident(r, "troupe_returns")
            end
        end, 0.5)
    end

    local function prize(s, grant)
        local f = cm:get_faction(s.owner)
        if not f or f:is_null_interface() then return end
        local unit = batch.pool_entry(f, dance.regiment)
        if unit then
            cm:set_mercenary_pool_unit_scripted_capacity_bonus(unit, grant and 0 or -1, "ulu_glade")
        elseif grant then
            cm:add_unit_to_faction_mercenary_pool(f, dance.regiment, "wh_dlc04_emp_units_of_renown_pool",
                1, 100, 1, 0.1, "", "", "", true, dance.regiment)
        end
    end

    local function unlock(who)
        local f = cm:get_faction(who)
        if not f or f:is_null_interface() or f:has_effect_bundle("ulu_loec_victory") then return end
        local bundle = cm:create_new_custom_effect_bundle("ulu_loec_victory")
        bundle:set_duration(0)
        bundle:add_effect("ulu_loec_encore_charge", "faction_to_force_own", 1)
        bundle:add_effect("ulu_loec_rank", "faction_to_faction_own", 9)
        cm:apply_custom_effect_bundle_to_faction(bundle, f)
    end

    -- Resolve live forces by BOTH IDs and faction. A later army using a
    -- recycled CQI must never be ordered, disbanded or credited for the raid.
    local function commander(host, entry)
        local lord = cm:get_character_by_cqi(entry.lord)
        if lord and not lord:is_null_interface() and lord:has_military_force()
            and lord:faction():name() == host and lord:military_force():command_queue_index() == entry.force then
            return lord
        end
    end

    local function disband(raid)
        for _, entry in ipairs(raid.armies) do
            local lord = commander(raid.host, entry)
            if lord then cm:kill_character(cm:char_lookup_str(lord), true, true) end
        end
    end

    local function finish()
        local job = state().loec_cleanup
        if not job then return end
        local r = cm:get_region(job.key)
        if job.raze and not r:is_abandoned() then
            -- The AI can sack a minor settlement and leave its defeated
            -- owner in place. Only these two factions took part in the loss.
            local owner = r:owning_faction():name()
            if owner == job.host or owner == job.defeated then cm:set_region_abandoned(job.key) end
        end
        state().loec_cleanup = nil
        disband(job)
    end

    local function later(raid, raze)
        raid.raze = raze
        state().loec_cleanup = raid
        cm:callback(finish, 0.3)
    end

    function dance.transfer(r)
        local job = state().loec_cleanup
        if job and job.raze and job.key == r:name() then cm:callback(finish, 0.1) end
    end

    function dance.remove(s)
        if s.phase == "glade" then prize(s, false) end
        if s.phase == "last_dance" then cm:remove_effect_bundle_from_region("ulu_loec_watch", s.key) end
        if s.raid then
            -- During a defeated settlement defence the slot can disappear
            -- before BattleCompleted. Keep the short-lived battle record.
            local battle = state().loec_battle
            if not battle or not battle.assault or battle.key ~= s.key then later(s.raid) end
        end
    end

    local function delay(s, r)
        s.deployment_delay = (s.deployment_delay or 0) + 1
        if s.deployment_delay >= 3 and close(s) then incident(r, "dance_broken") end
    end

    local function mobilise(s, r)
        if r:garrison_residence():is_under_siege() then
            -- The other besieger has priority. Never interfere with its army.
            s.deployment_delay = 0
            return
        end
        local invasion, host = dance.invasions[s.scenario]
        for _, key in ipairs(invasion.hosts) do
            local f = cm:get_faction(key)
            if f and not f:is_null_interface() and f:is_dead() and f:military_force_list():num_items() == 0 then
                host = key
                break
            end
        end
        if not host then return delay(s, r) end
        local raid = {host=host, key=s.key, armies={}, turn=cm:turn_number()}
        for index = 1, 2 do
            local x, y
            for distance = index, 6 do
                x, y = cm:find_valid_spawn_location_for_character_from_settlement(host, s.key, false, true, distance)
                if x and x >= 0 and y >= 0 then break end
            end
            if x and x >= 0 and y >= 0 then
                cm:create_force_with_general(host, invasion[index], s.key, x, y, "general",
                    invasion.lord, "", "", "", "", false, function(id, force)
                        local c = cm:get_character_by_cqi(id)
                        if not c or c:is_null_interface() or not c:has_military_force() then return end
                        local entry = {lord=id, force=force or c:military_force():command_queue_index()}
                        raid.armies[index] = entry
                        cm:cai_disable_movement_for_character(cm:char_lookup_str(c))
                    end, true)
            end
            if not raid.armies[index] then
                disband(raid)
                return delay(s, r)
            end
        end
        -- A premature declaration lets the pair reinforce unrelated field
        -- attacks before their first turn. Issue orders in the AI's own phase.
        s.deployment_delay, s.raid = nil, raid
    end

    local function attack(context)
        local host = context:faction()
        local s, r = troupe()
        local raid = s and s.raid
        if not raid or not r or raid.host ~= host:name() or raid.ordered == cm:turn_number() then return end
        local lead = commander(raid.host, raid.armies[1])
        local ally = commander(raid.host, raid.armies[2])
        if not lead or not ally then
            if close(s) then incident(r, "dance_broken") end
            return
        end
        if r:garrison_residence():is_under_siege() and not lead:is_besieging() then
            s.deployment_delay = 0
            return
        end
        if not host:at_war_with(r:owning_faction()) then cm:force_declare_war(raid.host, s.owner, false, false) end
        if not host:at_war_with(r:owning_faction()) then return end
        raid.ordered, s.deployment_delay = cm:turn_number(), nil
        local lookup = cm:char_lookup_str(lead)
        cm:replenish_action_points(lookup)
        cm:cai_disable_movement_for_character(lookup)
        cm:enable_movement_for_character(lookup)
        cm:attack_region(lookup, s.key, true)
    end

    function dance.tick(s, r, turn)
        if s.phase == "clearing" and turn > s.cleared then
            if not s.reprise and cm:model():random_percent(1) then s.reprise = turn end
            if s.reprise then return_later(s) end
        elseif s.phase == "last_dance" then
            prepare(s, r)
            if turn < s.due then return end
            if not s.raid then return mobilise(s, r) end
            local raid = s.raid
            if not commander(raid.host, raid.armies[1]) or not commander(raid.host, raid.armies[2])
                or turn >= raid.turn + 3 then
                if close(s) then incident(r, "dance_broken") end
            end
        end
    end

    local function assault(raid)
        if not raid or not raid.ordered then return false end
        local present = {}
        for i = 1, cm:pending_battle_cache_num_attackers() do
            local lord, force, host = cm:pending_battle_cache_get_attacker(i)
            if i == 1 and (host ~= raid.host or force ~= raid.armies[1].force) then return false end
            if host == raid.host then present[force] = lord end
        end
        for _, army in ipairs(raid.armies) do
            if present[army.force] ~= army.lord then return false end
        end
        return true
    end

    local function clear_bonus(battle)
        for _, id in ipairs(battle.defenders) do
            local army = cm:get_military_force_by_cqi(id)
            if army and not army:is_null_interface() and army:has_effect_bundle("ulu_loec_defence") then
                cm:remove_effect_bundle_from_force("ulu_loec_defence", id)
            end
        end
    end

    -- A garrison can reinforce an unrelated field battle. Bind the bonus to
    -- a real contested settlement defence and use just one source of charges.
    function dance.pending(pb)
        local data = state()
        if data.loec_battle then clear_bonus(data.loec_battle) data.loec_battle = nil end
        local s, r = troupe()
        if not r or waiting(s) or not defence(pb, s.owner) then return end
        local region = pb:region_data():region()
        if region:is_null_interface() or region:name() ~= s.key then return end
        local battle = {key=s.key, owner=s.owner, defenders={}}
        data.loec_battle = battle
        if assault(s.raid) then battle.assault = s.raid end
        for i = 1, cm:pending_battle_cache_num_defenders() do
            local _, id, who = cm:pending_battle_cache_get_defender(i)
            if who == s.owner then
                local army = cm:get_military_force_by_cqi(id)
                if army and not army:is_null_interface() then
                    local bundle = cm:create_new_custom_effect_bundle("ulu_loec_defence")
                    bundle:set_duration(0)
                    local function add(effect, amount) bundle:add_effect(effect, "force_to_force_own", amount) end
                    if s.phase == "last_dance" then
                        add("wh_main_effect_force_stat_melee_defence", 10)
                        add("wh_main_effect_force_stat_leadership", 15)
                        add("wh_main_effect_force_stat_ammunition", 50)
                    end
                    if #battle.defenders == 0 then
                        add("ulu_loec_renewal_charge", 1)
                        if s.phase == "last_dance" then
                            for _, spell in ipairs({"earth", "thorns", "dwellers", "despair", "encore"}) do
                                add("ulu_loec_" .. spell .. "_charge", 1)
                            end
                        end
                    end
                    battle.defenders[#battle.defenders + 1] = id
                    cm:apply_custom_effect_bundle_to_force(bundle, army)
                end
            end
        end
    end

    function dance.completed(pb)
        local data = state()
        local battle = data.loec_battle
        if not battle then return end
        data.loec_battle = nil
        clear_bonus(battle)
        local raid = battle.assault
        if not raid or not pb:has_been_fought() or not assault(raid) then return end
        local region = pb:region_data():region()
        if region:is_null_interface() or region:name() ~= battle.key or not defence(pb, battle.owner) then return end
        local s, r = troupe()
        local held = r and s.key == battle.key and s.owner == battle.owner and s.phase == "last_dance"
        if pb:attacker_won() then
            if held then s.raid = nil close(s) end
            raid.defeated = battle.owner
            later(raid, true)
        elseif pb:defender_won() and held then
            if not transform(s, "glade") then return end
            s.raid, s.due, s.scenario, s.deployment_delay = nil, nil, nil, nil
            cm:remove_effect_bundle_from_region("ulu_loec_watch", s.key)
            data.loec_winners = data.loec_winners or {}
            data.loec_winners[s.owner] = true
            unlock(s.owner)
            prize(s, true)
            batch.sync(s, r)
            incident(r, "last_step")
            later(raid)
        elseif not held then
            later(raid)
        end
    end

    function dance.restore()
        local data = state()
        if data.loec_cleanup then cm:callback(finish, 0.3) end
        for who in pairs(data.loec_winners or {}) do unlock(who) end
        local s, r = troupe()
        if not r then return end
        if s.phase == "last_dance" then
            prepare(s, r)
            if s.announcement then announce(s) end
        elseif s.phase == "clearing" and s.reprise then return_later(s) end
    end

    function dance.listen()
        core:add_listener("ulu_dance_warning", "IncidentOccuredEvent", function(c)
            return warnings[c:dilemma()] ~= nil and c:faction():is_human()
        end, warning, true)
        core:add_listener("ulu_dance_attack", "FactionBeginTurnPhaseNormal", function(c)
            local s = troupe()
            return s and s.raid and s.raid.host == c:faction():name() or false
        end, attack, true)
    end
end
