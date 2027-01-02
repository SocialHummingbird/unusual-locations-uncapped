-- The tower's marker survives its collapse. Only its own Grey Seer can
-- decide the defence, even if the garrison reinforces another battle.
do
    local function commander(raid)
        local lord = cm:get_character_by_cqi(raid.lord)
        if lord and not lord:is_null_interface() and lord:has_military_force()
            and lord:faction():name() == raid.host and lord:military_force():command_queue_index() == raid.force then
            return lord
        end
    end

    local function dismiss(raid)
        local lord = commander(raid)
        if lord then cm:kill_character(cm:char_lookup_str(lord), true, true) end
    end

    function fourth.bell_remove(s)
        if s.phase == "cracked" then cm:remove_effect_bundle_from_region("ulu_shard", s.key) end
        local battle = state().bell_battle
        if s.raid and not (battle and battle.raid and battle.raid.force == s.raid.force) then
            local raid = s.raid
            cm:callback(function() dismiss(raid) end, 0.2)
        end
    end

    local function abandon(s, r)
        if close(s) then incident(r, "scattered_rats") end
    end

    local function deploy(s, r)
        local turn = cm:turn_number()
        if s.raid or s.tried == turn then return end
        s.tried = turn
        if r:garrison_residence():is_under_siege() then return end
        if (s.failures or 0) >= 3 then return abandon(s, r) end
        s.failures = (s.failures or 0) + 1
        for _, host in ipairs({"wh2_main_skv_skaven_qb1", "wh2_main_skv_skaven_qb2", "wh2_main_skv_skaven_qb3"}) do
            local ai = cm:get_faction(host)
            if ai and not ai:is_null_interface() and ai:is_dead() and ai:military_force_list():num_items() == 0
                and not (state().raids or {})[host] then
                for distance = 1, 6 do
                    local x, y = cm:find_valid_spawn_location_for_character_from_settlement(host, s.key, false, true, distance)
                    if x and x >= 0 and y >= 0 then
                        local army = string.rep("wh2_main_skv_inf_stormvermin_0,", 6)
                            .. string.rep("wh2_main_skv_inf_clanrats_0,", 4)
                            .. "wh2_main_skv_art_plagueclaw_catapult,wh2_main_skv_art_plagueclaw_catapult"
                        cm:create_force_with_general(host, army, s.key, x, y, "general",
                            "wh2_main_skv_grey_seer_ruin", "", "", "", "", false, function(id)
                                local lord = cm:get_character_by_cqi(id)
                                if not lord or lord:is_null_interface() or not lord:has_military_force() then return end
                                s.raid = {host=host, key=s.key, owner=s.owner, turn=turn, lord=id,
                                    force=lord:military_force():command_queue_index()}
                                cm:cai_disable_movement_for_character(cm:char_lookup_str(lord))
                            end, true)
                        return
                    end
                end
            end
        end
    end

    function fourth.bell_attack(context)
        local host = context:faction()
        local s, r = batch.current("bell")
        local raid = s and s.raid
        if not raid or raid.host ~= host:name() or raid.ordered == cm:turn_number() then return end
        local lord = commander(raid)
        if not lord then return abandon(s, r) end
        if r:garrison_residence():is_under_siege() and not lord:is_besieging() then return end
        if not host:at_war_with(r:owning_faction()) then cm:force_declare_war(raid.host, s.owner, false, false) end
        if not host:at_war_with(r:owning_faction()) then return end
        raid.ordered = cm:turn_number()
        local lookup = cm:char_lookup_str(lord)
        cm:replenish_action_points(lookup)
        cm:cai_disable_movement_for_character(lookup)
        cm:enable_movement_for_character(lookup)
        local city = r:settlement()
        if not raid.breached and city:is_walled_settlement() and city:number_of_wall_breaches() < 2 then
            cm:set_settlement_wall_health(city, 2)
        end
        raid.breached = true
        cm:attack_region(lookup, s.key, true)
    end

    local function breach(s, r)
        if s.phase ~= "breach" then
            if not transform(s, "breach") then return end
            fourth.sync(s, r)
            incident(r, "bell_assault")
        end
        if not s.raid then return deploy(s, r) end
        if not commander(s.raid) or cm:turn_number() >= s.raid.turn + 3 then abandon(s, r) end
    end

    function fourth.bell_choice(s, r, pull)
        if s.count < 10 or s.count >= 13 or s.ringing then return false end
        if not pull then
            s.ringing, s.last = true, cm:turn_number()
            return true
        end
        if not close(s) then return false end
        each(r:slot_list(), function(slot)
            if slot:has_building() and slot:type() ~= "primary" then
                local b = slot:building()
                cm:instant_set_building_health_percent(s.key, b:name(), math.max(1, b:percent_health()-50))
            end
        end)
        return true
    end

    local function silent(s, r)
        if close(s) then incident(r, "silence") end
    end

    -- Released towers may already have passed ten. Adopt their exact count
    -- without paying again, rerolling corruption or discarding a pending choice.
    function fourth.bell_restore(s, r)
        if s.phase == "cracked" then return end
        if s.count >= 13 then
            if s.phase ~= "breach" then breach(s, r) end
        elseif corruption(r, "skaven") <= 0 then silent(s, r)
        elseif s.count >= 10 and not s.ringing and not s.pending then offer(s, r, "strokes") end
    end

    function fourth.bell_tick(s, r)
        if s.phase == "cracked" then return end
        if s.count >= 13 then return breach(s, r) end
        local value = corruption(r, "skaven")
        if value <= 0 then return silent(s, r) end
        if s.count >= 10 and not s.ringing then return offer(s, r, "strokes") end
        local function change(n)
            cm:change_corruption_in_province_by(r:province_name(), "wh3_main_corruption_skaven", n, "events")
            return corruption(r, "skaven")
        end
        cm:treasury_mod(s.owner, 13 * math.floor(value))
        value = change(cm:random_number(3) == 1 and -13 or 13)
        if value <= 0 then return silent(s, r) end
        for i = 1, 3 do
            if s.count == 12 and value < 100 then break end
            if cm:model():random_percent(value) then
                s.count = s.count + 1
                if s.count == 13 then return breach(s, r) end
                if value < 100 then value = change(math.min(5, 100-value)) end
                if s.count == 10 then break end
            end
        end
        fourth.sync(s, r)
        if s.count == 10 and not s.ringing then offer(s, r, "strokes") end
    end

    local function siege(pb, key, owner)
        if not cm:pending_battle_cache_faction_is_defender(owner)
            or not (pb:has_contested_garrison() or pb:siege_battle() or pb:battle_type() == "settlement_standard") then
            return false
        end
        local region = pb:region_data():region()
        return not region:is_null_interface() and region:name() == key
    end

    local function matches(raid)
        if not raid or not raid.ordered or cm:pending_battle_cache_num_attackers() < 1 then return false end
        local lord, force, host = cm:pending_battle_cache_get_attacker(1)
        return raid.host == host and raid.force == force and raid.lord == lord
    end

    local function clear_spell()
        local id = state().bell_defender
        if not id then return end
        state().bell_defender = nil
        local army = cm:get_military_force_by_cqi(id)
        if army and not army:is_null_interface() and army:has_effect_bundle("ulu_cracked") then
            cm:remove_effect_bundle_from_force("ulu_cracked", id)
        end
    end

    function fourth.bell_pending(pb)
        clear_spell()
        state().bell_battle = nil
        local s = batch.current("bell")
        if not s or (not s.raid and s.phase ~= "cracked") or not siege(pb, s.key, s.owner) then return end
        if matches(s.raid) then
            state().bell_battle = {raid=s.raid}
        elseif s.phase == "cracked" then
            -- One carrier for the entire defending side, including a lone garrison.
            for i = 1, cm:pending_battle_cache_num_defenders() do
                local _, id, who = cm:pending_battle_cache_get_defender(i)
                if who == s.owner then
                    local army = cm:get_military_force_by_cqi(id)
                    if army and not army:is_null_interface() then
                        local bundle = cm:create_new_custom_effect_bundle("ulu_cracked")
                        bundle:set_duration(0)
                        bundle:add_effect("ulu_thirteenth_charge", "force_to_force_own", 1)
                        cm:apply_custom_effect_bundle_to_force(bundle, army)
                        state().bell_defender = id
                        return
                    end
                end
            end
        end
    end

    -- Give the engine time to resolve occupation or sacking. Never take a
    -- settlement from a third party on the strength of an earlier battle.
    function fourth.bell_resume()
        local raid = state().bell_result
        if not raid then return end
        state().bell_result = nil
        if raid.held then return dismiss(raid) end
        local r = cm:get_region(raid.key)
        if not r:is_abandoned() then
            local who = r:owning_faction():name()
            if who ~= raid.owner and who ~= raid.host then return end
        end
        local ids = {}
        each(r:foreign_slot_managers(), function(manager)
            local f = manager:faction()
            if f:subculture() == "wh2_main_sc_skv_skaven" then ids[#ids+1] = f:command_queue_index() end
        end)
        for _, id in ipairs(ids) do cm:remove_faction_foreign_slots_from_region(id, r:cqi()) end
        if r:is_abandoned() or r:owning_faction():name() ~= raid.host then cm:transfer_region_to_faction(raid.key, raid.host) end
        cm:trigger_incident_with_targets(cm:get_faction(raid.owner):command_queue_index(), "ulu_thirteen", 0,0,0,0,r:cqi(),0)
    end

    function fourth.bell_completed(pb)
        clear_spell()
        local battle = state().bell_battle
        if not battle then return end
        state().bell_battle = nil
        local raid = battle.raid
        if not pb:has_been_fought() or not matches(raid) or not siege(pb, raid.key, raid.owner) then return end
        local s, r = batch.current("bell")
        if s and (s.key ~= raid.key or s.owner ~= raid.owner or not s.raid or s.raid.force ~= raid.force) then return end
        if pb:attacker_won() then
            if s then s.raid = nil close(s) end
        elseif pb:defender_won() and s then
            if not transform(s, "cracked") then return end
            s.raid, raid.held = nil, true
            fourth.sync(s, r)
            incident(r, "cracked")
        else return end
        state().bell_result = raid
        cm:callback(fourth.bell_resume, 0.3)
    end
end
