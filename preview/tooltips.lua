-- The campaign owns every value. The renderer may read a site's saved record
-- and update the open panel, but must never initialise or sync the site.
local tooltip_keys
do
    local corruptions = {
        skaven="Skaven", vampiric="Vampiric", chaos="Chaos Undivided", khorne="Khorne",
        nurgle="Nurgle", slaanesh="Slaanesh", tzeentch="Tzeentch"
    }
    local function value(key, s, r)
        local n, phase = s.count, s.phase
        local deciding = s.pending or s.request
        if key == "event" then
            if deciding then return "A decision awaits you" end
        elseif key == "flasks" then return "Blood flasks filled " .. n .. "/3"
        elseif key == "scrap" then return "Scraplauncher construction " .. n .. "% per turn"
        elseif key == "wagons" then return "Wagons filled " .. n .. "/3"
        elseif key == "road" or key == "lit" then
            if cm:turn_number() < (s.dark_until or 0) then
                if key == "road" then return "Lamps doused. Ambush success +50% here" end
                return "Ambush defence suspended while the road is dark", "white"
            end
        elseif key == "attack" then
            if s.decided then return false end
            if deciding then return "An enemy is on the road. A decision awaits you." end
        elseif key == "rising" then
            if s.spent then return false end
            if deciding then return "The Red Crown awaits your decision" end
            return "2% chance of an uprising each turn"
        elseif key == "challenge" then
            if s.host then return "Defeat the Blood Dragon’s army to win the duel", "red" end
            if deciding then return "The knight awaits your answer" end
            if s.started < cm:turn_number() then return "Bring one of your Lords here to answer the challenge" end
        elseif key == "hunt" then
            if s.must_spawn or s.deployed then return "Hunt down the Beastlord’s army", "red" end
        elseif key == "slayers" then
            if r:owning_faction():subculture() == third.dwf then
                return "Rank 5 Slayers for hire " .. third.vacancies(s) .. "/3 at 900 gold each", "green"
            end
            return false
        elseif key == "reserve" then
            if s.reserve and s.reserve >= cm:turn_number() then return "Select a Lord here to collect the waiting Gyrocopters" end
            return false
        elseif key == "risk" then
            local odds = third.escape_risk(r)
            if odds == 0 then return "No escape risk at 0 Control or above", "green" end
            return "Current escape risk " .. odds .. "% per turn", "red"
        elseif key == "joints" then
            local paused = phase == "regulars" and third.vacancies(s) <= 0
            return "Joints roasted " .. n .. "/3" .. (paused and "   Cooking paused at capacity" or "")
        elseif key == "stock" then
            return "Maneaters waiting " .. (s.stock or 0) .. "/2. Select a Lord here to hire them."
        elseif key == "paid" then return "Gold collected " .. n .. "/2,000"
        elseif key == "learned" then return "Technologies completed " .. n .. "/3"
        elseif key == "relations" then
            return "Relations with Lizardmen " .. (n == 0 and 0 or -10 * n) .. " (−10 per technology)", n == 0 and "white" or "red"
        elseif key == "silent" then
            if not r:settlement():is_walled_settlement() then return "Restore the walls to bring back the guardians", "red" end
            return "The sleepers can defend the walls but cannot sally out"
        elseif key == "statues" then
            if r:owning_faction():subculture() == third.tmb and r:settlement():is_walled_settlement() then
                return "Unit capacity +2 each for Ushabti and Ushabti (Great Bows)", "green"
            end
            return false
        elseif key == "broods" then
            if n >= 3 then return "Broods ready 3/3   No room to hatch" end
            return "Broods ready " .. n .. "/3   One hatches every two turns"
        elseif key == "appetite" then return "Growth " .. (n == 0 and 0 or -20 * n) .. " (−20 per brood)", n == 0 and "white" or "red"
        elseif key == "release" then
            if s.siege then return "No more releases during this siege", "white" end
            return "Once per siege, all broods attack for 8% damage each"
        elseif key == "squig_hire" then
            if r:owning_faction():subculture() == third.grn then
                return "Select a Lord here to trade one brood for a Squig Herd or three for a Colossal Squig", "green"
            end
            return false
        elseif key == "tolls" then return "Tolls " .. n .. "/13   Skaven corruption " .. math.floor(corruption(r, "skaven"))
        elseif key == "receipts" then return "+" .. 13 * math.floor(corruption(r, "skaven")) .. " gold per turn"
        elseif key == "prophecy" then
            if s.deployed or s.must_spawn then return "Defeat the invading army to save the settlement!", "red" end
            if deciding then return "The hour of doom has come" end
        elseif key == "eggs" then return "Eggs hatched " .. n .. "/3"
        elseif key == "mammoth" then
            if r:owning_faction():subculture() ~= "wh_dlc08_sc_nor_norsca" then return false end
            return "An extra War Mammoth is available through Regiments of Renown", "green"
        elseif key == "divers" then
            local uses = r:owning_faction():subculture() == third.grn and 3 or 2
            return "Doom Diver Strikes ×" .. uses .. " per battle for your armies in this province"
        elseif key == "guard" then return "Grave Guard mustered " .. n .. "/4   One regiment per turn"
        elseif key == "places" then return "Places filled " .. n .. "/12   +1 per turn, +1 for farms, +1 for armies"
        elseif key == "feast" then
            if phase == "maw" then return "One-off milestones at 3 and 6 places. Feast every 12." end
            if not s.horn then return "One-off milestone at 6 places. Feast every 12." end
            if s.fed then return "The Maw once per battle. Every 12 places heals your armies here by 10%.", "green" end
            return "Every 12 places heals your armies in the province by 10%"
        elseif key == "trade" then return "+" .. fourth.trade_share(r:owning_faction()) .. " gold per turn (10% of factionwide trade)"
        elseif key == "convoy" then
            if s.found and s.lord then return "The last convoy awaits your decision" end
            if s.found or fourth.no_slavers() then return "End a turn here with one of your Lords to find the last convoy" end
        elseif key == "chivalry" then
            if r:owning_faction():subculture() == "wh_main_sc_brt_bretonnia" then return "Chivalry +2 per turn" end
            return false
        elseif key == "brew" then
            if r:owning_faction():subculture() == fifth.nurgle then
                return "Infections +" .. (phase == "strain" and 200 or 100) .. " per turn", "green"
            end
            return "Growth −40 in this province", "red"
        elseif key == "champions" then
            if n == 2 then return "Recruits trained 2/3   The next is a champion!" end
            return "Local melee infantry trained " .. n .. "/3"
        elseif key == "prize" then
            if s.winner then return false end
        elseif key == "taint" and corruptions[s.taint] then
            local chapter = phase == "chapter"
            return corruptions[s.taint] .. " corruption " .. (chapter and "−8" or "+5") .. " per turn", chapter and "green" or "red"
        elseif key == "favours" then return "Enemy field armies destroyed " .. n .. "/3"
        elseif key == "voice" then
            if deciding then return "The shrine awaits your answer" end
            if n >= 3 then return "End a turn here with the Lord who will answer the shrine" end
            return "Each enemy field army you destroy anywhere earns a Favour"
        end
    end

    local timer = "ulu_building_tooltips"
    local keys, colours = {}, {}
    -- Some foreign garrisons expose only part of the roster to the native
    -- card list. Leave those cards in place and name just the missing units.
    local function supplement(row, list, label)
        local cards = find_uicomponent(list, "building_info_garrison_effects")
        if not cards or not cards:Visible() then return end
        local entries = find_uicomponent(cards, "entry_parent")
        if not entries then return end
        local shown, missing = {}, {}
        for i = 0, entries:ChildCount() - 1 do
            local unit = UIComponent(entries:Find(i))
            if unit:Visible() then
                local name = find_uicomponent(unit, "unit_name")
                local size = find_uicomponent(unit, "garrison_size")
                if name and size then
                    local id = name:GetStateText()
                    shown[id] = (shown[id] or 0) + (tonumber((size:GetStateText())) or 0)
                end
            end
        end
        if not next(shown) then return end
        for number, unit in label:gmatch("(%d+) × ([^,]+)") do
            local extra = tonumber(number) - (shown[unit] or 0)
            if extra > 0 then missing[#missing+1] = extra .. " × " .. unit end
        end
        if #missing == 0 then
            row:SetVisible(false)
        else
            row:SetStateText("[[col:green]]Additional garrison   " .. table.concat(missing, ", ") .. "[[/col]]")
        end
    end

    -- WH3 caches the grey/active state of contextual entries across hovers.
    -- Re-read the condition without asking the campaign to rebuild the slot.
    local function enabled(key, s, r)
        if key == "event" then
            if s.kind == "loaf" then return r:public_order() >= 25 end
            if s.kind == "caps" then return r:development_points() >= 4 end
            if s.kind == "cauldron" then return corruption(r, "nurgle") >= 50 end
        elseif s.kind == "loaf" then
            -- The only other conditional row is the native extra Control.
            return r:public_order() < -50
        elseif key == "winds" then return corruption(r, "tzeentch") >= 50
        elseif key == "lit" then return r:public_order() >= 50
        elseif key == "rampage" or key == "breach" then return corruption(r, "skaven") >= 100
        elseif key == "low" then return third.escape_risk(r) == 10
        elseif key == "riot" then return third.escape_risk(r) == 25
        elseif key == "faith" then return r:public_order() < 0
        elseif key == "prophecy" then
            return r:public_order() >= 100 and cm:get_total_corruption_value_in_region(r) == 0
        end
    end

    local function refresh(list, s, r)
        for i = 0, list:ChildCount() - 1 do
            local row = UIComponent(list:Find(i))
            if row:Visible() then
                local id = row:Id()
                if id:match("^building_info_contextual_effect_entry") then
                    local children = find_uicomponent(row, "effect_list")
                    if children then
                        if s.kind == "prophet" and (s.deployed or s.must_spawn) then
                            local heading = find_uicomponent(row, "tx_effect_requirement")
                            if heading and heading:GetStateText():match("all corruption") then
                                heading:SetVisible(false)
                            end
                        end
                        refresh(children, s, r)
                    end
                else
                    local text = row:GetStateText()
                    local label = text:match("^%[%[col:%a+%]%](.*)%[%[/col%]%]")
                    local key = keys[label] or keys[text]
                    if id:match("^entry_effect") then
                        local on = enabled(key, s, r)
                        local target = on and "active" or "inactive"
                        if on ~= nil and row:CurrentState() ~= target then
                            row:SetState(target)
                            row:SetStateText(text) -- SetState restores the template caption.
                        end
                    end
                    local guard = label and label:match("^%[%[col:green%]%]Garrison   (.*)%[%[/col%]%]$")
                    if guard then
                        supplement(row, list, guard)
                    elseif key then
                        local display, colour = value(key, s, r)
                        if display == false then
                            row:SetVisible(false)
                        elseif display then
                            local detail = text:match("%[%[img:icon_tooltip_available%]%]%[%[/img%]%]") or ""
                            local painted = "[[col:" .. (colour or colours[key]) .. "]]" .. display .. "[[/col]]" .. detail
                            if text ~= painted then row:SetStateText(painted) end
                            keys[painted] = key
                        end
                    end
                end
            end
        end
    end

    local function render()
        local data = cm:get_saved_value(save_key)
        if not data or not tooltip_keys then return end
        local list = find_uicomponent(core:get_ui_root(), "settlement_panel", "settlement_list")
        if not list or not list:Visible() then return end
        for i = 0, list:ChildCount() - 1 do
            local town = UIComponent(list:Find(i))
            local s = data.sites[town:Id():match("^CcoCampaignSettlement(.+)$")]
            if s and town:Visible() then
                local slots_ui = find_uicomponent(town, "settlement_view", "discovered_views",
                    "settlement_hostile_slots", "wh3_minor_cults", "slots")
                if slots_ui and slots_ui:Visible() then
                    for j = 0, slots_ui:ChildCount() - 1 do
                        local slot = UIComponent(slots_ui:Find(j))
                        if slot:Visible() then
                            local tip = find_uicomponent(slot, "slot_entry", "square_building_button", "building_information")
                            if tip and tip:Visible() then
                                local effects = find_uicomponent(tip, "effects_list")
                                local r = active(s)
                                if effects and r then refresh(effects, s, r) end
                            end
                        end
                    end
                end
            end
        end
    end

    if real_timer and UIComponent then
        local function settlement(c) return c.string == "settlement_panel" end
        core:add_listener(timer .. "_open", "PanelOpenedCampaign", settlement, function()
            for key, effect in pairs(tooltip_keys or {}) do
                local text = common.get_localised_string("effects_description_" .. effect)
                if text and text ~= "" then
                    keys[(text:gsub("%%%%", "%%"))] = key
                    colours[key] = text:match("col:(%w+)") or "yellow"
                end
            end
            real_timer.register_repeating(timer, 150)
        end, true)
        core:add_listener(timer, "RealTimeTrigger", function(c) return c.string == timer end, render, true)
        core:add_listener(timer .. "_close", "PanelClosedCampaign", settlement, function()
            real_timer.unregister(timer)
            keys = {}
        end, true)
    end
end
