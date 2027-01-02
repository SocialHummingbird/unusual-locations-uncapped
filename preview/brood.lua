-- The pens belong to one settlement, but Development Points belong to
-- its owner's share of the province. Only a new point can fill a vacancy.
do
    local watch = "ulu_cattle_shed_siege"
    local cancelling

    local function at_limit(points)
        return points >= cm:campaign_var_int_value("province_development_max_development_points")
    end

    -- At the cap WH3 reports zero Growth per turn and the threshold for a
    -- hypothetical *next* point. The provincial thresholds are triangular
    -- multiples of the campaign's growth step (125, 375, 750, 1250, 1875).
    function third.brood_cost(points)
        if at_limit(points) then
            return cm:campaign_var_int_value("province_development_threshold_calc_points_multiplier")
                * points * (points + 1) / 2
        end
    end

    local function remember(s, points)
        if not at_limit(points) then
            s.capped_on, s.excess = nil, nil
        elseif not s.capped_on then
            s.capped_on = cm:turn_number()
        end
        s.surplus = points
        if s.count == 3 then s.excess = nil end
    end

    local function hatch(s, r, number)
        if number <= 0 or s.count == 3 then return end
        s.count = math.min(3, s.count + number)
        if s.count == 3 then s.excess = nil end
        third.sync(s, r)
        third.refresh_ui()
    end

    function third.brood_growth(f)
        local s, r = batch.current("brood")
        if not s or s.owner ~= f:name() then return end
        -- Normal Growth has already been processed by FactionTurnEnd.
        -- Never count the round which earned the final point twice.
        remember(s, r:development_points())
        local turn = cm:turn_number()
        if not s.capped_on or s.capped_on >= turn or s.count == 3 or s.fed == turn then return end
        s.fed = turn
        local cost = third.brood_cost(s.surplus)
        local growth = common.get_context_value("CcoCampaignSettlement", r:settlement():key(),
            "FactionProvinceManagerContext.GrowthFactorList.Sum(IntValue)")
        if not growth or growth <= 0 or cost <= 0 then return end
        local total = (s.excess or 0) + growth
        s.excess = total % cost
        hatch(s, r, math.floor(total / cost))
    end

    local function in_province(q)
        local s, r = batch.current("brood")
        if s and q and not q:is_null_interface() and q:province_name() == r:province_name()
            and q:owning_faction():name() == s.owner then return s, r end
    end

    function third.brood_listeners(listen)
        listen("BuildingConstructionIssued", true, function(ctx)
            local s, r = in_province(ctx:garrison_residence():region())
            if s then remember(s, r:development_points()) end
        end)
        listen("RegionBuildingCancelled", true, function(ctx)
            local slot = ctx:slot()
            local s = in_province(slot:region())
            if not s or slot:name() ~= "primary" then return end
            -- WH3 sends this before returning the points. The synchronous
            -- refund then raises the very same event as a genuine gain.
            cancelling = s
            cm:callback(function() cancelling = nil end, 0.1)
        end)
        listen("RegionGainedDevelopmentPoint", true, function(ctx)
            local s, r = in_province(ctx:region())
            if not s then return end
            local points = r:development_points()
            local gain = points - s.surplus
            remember(s, points)
            if cancelling == s then cancelling = nil return end
            hatch(s, r, gain)
        end)
    end

    -- A withdrawal can leave no battle or SiegeLifted notification. Watch
    -- only an active siege and retire its guard as soon as it ends.
    function third.clear_siege(s)
        s.siege, s.besieger = false, nil
        cm:remove_callback(watch)
    end
    function third.watch_siege(s, lord)
        s.siege = true
        if lord and not lord:is_null_interface() then s.besieger = lord:command_queue_index() end
        cm:remove_callback(watch)
        cm:repeat_callback(function()
            local home = active(s)
            if not home or (not cm:is_processing_battle() and not home:garrison_residence():is_under_siege()) then
                third.clear_siege(s)
            end
        end, 0.5, watch)
    end

    function third.init_brood(s, r, discovery)
        local points = r:development_points()
        if discovery then s.count = math.min(3, points) end
        s.hatch = nil -- Retire the r2.11 timer without paying out a second starting stock.
        remember(s, points)
        local garrison = r:garrison_residence()
        if garrison:is_under_siege() then third.watch_siege(s, garrison:besieging_character())
        else third.clear_siege(s) end
    end
end
