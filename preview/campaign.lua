local function restore()
    dance.restore()
    fourth.bell_resume()
    third.migrate_losses()
    for key, report in pairs(state().feathers or {}) do common.set_context_value(key, report) end
    -- The previous six entries had no timers or counters. Adopt a surviving
    -- building once and begin its story on the first turn of the upgrade.
    for _, entry in ipairs(MINOR_CULT_LIST) do
        local kind = entry.key:match("^mc_ulu_(.+)$")
        if kind and catalogue[kind] then
            local data = entry.cult.saved_data
            local key = data.region_key
            if data.status == 1 and key and key ~= "" and not state().sites[key]
                and MINOR_CULT_REGIONS[key] == entry.key then
                local region = cm:get_region(key)
                if region and site_building(region) == "ulu_" .. kind .. "_1" then
                    local migrated = start(kind, region)
                    if kind == "muster" or kind == "roost" then transform(migrated, kind) end
                end
            end
        end
    end
    visit(function(s, region)
        if s.kind == "cairn" and not third.may_hold(region:owning_faction():subculture()) then
            close(s)
            return
        end
        if s.kind == "pits" and not s.locksmith then batch.upgrade_pits(s, region:owning_faction(), true) end
        if s.kind == "manann" then batch.upgrade_temple(s) end
        -- WH3 saves the settlement army separately. An old Roost already
        -- lists the new defenders in its tooltip but needs one actual recount.
        if s.kind == "roost" and not s.crowmen then s.crowmen = transform(s, "roost") end
        batch.sync(s, region)
        batch.train_here(s, region)
        if s.kind == "brood" then third.init_brood(s, region, false) end
        third.sync(s, region)
        fourth.sync(s, region)
        if s.kind == "bell" then fourth.bell_restore(s, region) end
        fifth.sync(s, region)
        apply_arrears(s, region)
        -- A save can fall between consuming a wagon and the deferred menu.
        if not s.pending then
            if s.phase == "exchange" and s.request == "exchange" then
                offer(s, region, "exchange")
            elseif s.kind == "prophet" and s.request == "doom" and s.phase ~= "order"
                and not s.deployed and not s.must_spawn then
                offer(s, region, "doom")
            end
        end
        if s.kind == "crown" or s.kind == "exchange" or s.kind == "lanterns" or s.phase == "company" then
            refresh_province(region)
        end
    end)
end

cm:add_post_first_tick_callback(function()
    if not registered or not MINOR_CULT_REGIONS or not cm:get_faction(owner) then return end
    third.protect_cairn()
    restore()
    batch.remember_serving()
    batch.order_tips()
    fifth.install()
    local function listen(event, test, fn)
        core:add_listener("ulu_" .. event, event, test, fn, true)
    end
    listen("FactionTurnStart", true, turn_start)
    batch.listen(listen)
    third.listen(listen)
    fourth.listen(listen)
    fifth.listen()
    sixth.listen()
    seventh.listen()
    dance.listen()
    batch.listen_wreck()
    listen("FactionTurnEnd", true, function(c)
        batch.finish(c:faction())
        third.finish(c:faction())
        fourth.finish(c:faction())
        fifth.finish(c:faction())
        seventh.finish(c:faction())
        if c:faction():is_human() then
            investigate(c)
            -- WH3 sets is_factions_turn() early, before BuildingCompleted,
            -- WorldStartRound and the change to the next turn number.
            local data = state()
            data.ended_on = data.ended_on or {}
            data.ended_on[c:faction():name()] = cm:turn_number()
        end
    end)
    listen("PendingBattle", true, function()
        state().counted = false
        fifth.pending(cm:model():pending_battle())
        sixth.pending(cm:model():pending_battle())
        seventh.pending()
        batch.defenders()
        third.pending(cm:model():pending_battle())
        local pb = cm:model():pending_battle()
        dance.pending(pb)
        fourth.bell_pending(pb)
        if state().field_effects and pb:has_attacker() then refresh_lord(pb:attacker()) end
        if state().field_effects and pb:has_defender() then refresh_lord(pb:defender()) end
    end)
    listen("BattleCompleted", true, result)
    listen("DilemmaChoiceMadeEvent", function(c) return c:dilemma():match("^ulu_") ~= nil end, chosen)
    local function arrival(lord)
        if not lord or lord:is_null_interface() then return end
        if state().field_effects then refresh_lord(lord) end
        seventh.arrive(lord)
        if not lord:has_region() then return end
        local region = lord:region()
        local s = state().sites[region:name()]
        if s and active(s) then batch.arrival(s, region, lord) end
        third.arrive(lord, region)
        fourth.arrive(lord, region)
        fifth.arrive(lord, region)
        if s and s.phase == "lanterns" and active(s) then enemy(s, region, lord) end
    end
    for _, event in ipairs({"CharacterFinishedMovingEvent", "CharacterEntersGarrison",
                            "CharacterLeavesGarrison", "CharacterRecruited"}) do
        listen(event, true, function(c)
            if event == "CharacterRecruited" then batch.teach(c:character()) batch.caster(c:character()) third.recruit(c:character()) fifth.recruit(c:character()) end
            arrival(c:character())
        end)
    end
    listen("MilitaryForceCreated", true, function(c)
        local force = c:military_force_created()
        if force:has_general() then arrival(force:general_character()) end
    end)
    listen("ForeignSlotManagerRemovedEvent", function(c) return c:owner():name() == owner end, function(c)
        local key = c:region():name()
        local s = state().sites[key]
        if s and s.phase ~= "breach" and not changing[key] and vacant(key) then forget(s) end
    end)
    listen("RegionFactionChangeEvent", true, function(c)
        local region = c:region()
        dance.transfer(region)
        fourth.transfer(c,region)
        fifth.transfer(c,region)
        local s = state().sites[region:name()]
        if s and (region:is_abandoned() or region:owning_faction():name() ~= s.owner) then forget(s) end
        third.refresh_cairn(region)
        -- Resolve after the engine has finished the battle and handed over the settlement.
        local exchange = catalogue.exchange.saved_data.region_key
        local traders = state().sites[exchange]
        if traders and not traders.request and active(traders)
            and cm:get_region(exchange):province_name() == region:province_name() then
            cm:callback(function()
                local home = active(traders)
                if home and not traders.request then settle(traders, home) end
            end, 0.2)
        end
    end)
end)
