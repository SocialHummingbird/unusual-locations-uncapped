-- The campaign owns every value. The renderer may read a site's saved record
-- and update the open panel, but must never initialise or sync the site.
local tooltip_keys
do
    local corruptions = {
        skaven="Skaven", vampiric="Vampiric", chaos="Chaos Undivided", khorne="Khorne",
        nurgle="Nurgle", slaanesh="Slaanesh", tzeentch="Tzeentch"
    }
    local cooking
    local function collected(n)
        local total = tostring(n):gsub("^(%d)(%d%d%d)$", "%1,%2")
        return "Gold collected " .. total .. "/2,000"
    end
    local function value(key, s, r, vacancies)
        local n, phase = s.count, s.phase
        local deciding = s.pending or s.request
        if key == "end_times" then
            if not dance.warning_possible(s) then return false end
        elseif key == "dance_due" then
            local left = s.due - cm:turn_number()
            if left > 1 then return "Defend this settlement in " .. left .. " turns." end
            if left == 1 then return "Defend this settlement next turn." end
            if s.deployment_delay then return "The assault is delayed. Prepare to defend this settlement." end
            return "Defend this settlement against both armies."
        elseif key == "crow" then
            local chance = batch.crow_chance(r:owning_faction())
            if chance == 0 then return "No enemy Heroes in your territory\n0% chance of an event at the start of your turn." end
            return "While an enemy Hero is in your territory\n" .. chance .. "% chance of an event at the start of your turn."
        elseif key == "laps" then
            local left = math.max(0, (s.due or s.started+5)-cm:turn_number())
            local when = left == 0 and "Next race due" or "Next race in "..left..(left==1 and " turn" or " turns")
            return "One building takes 25% damage every 5 turns. "..when, "red"
        elseif key == "decision_derby" and not deciding then
            return "Races run: "..n.."/3. The third race triggers a dilemma."
        elseif key == "decision_strongbox" and not deciding then
            return "Items salvaged "..n.."/15. A rare item at 5, 10 and 15, then a dilemma."
        elseif key == "hungry" then
            return "Salvage "..(3-(n-15)%3).." more magical items for another rare item."
        elseif key == "standards" then
            return "Defeated field armies anywhere add standards. Standards "..n.."/5. Provincial recruit rank +"..n
        elseif key == "decision_altar" and s.issued and not deciding then
            return "The Unslain Goat · "..seventh.ranks[n+1]..". Victories "..n.."/6. At six, decide its commission."
        elseif key == "tempest" then
            local storm = (state().storms or {})[s.province]
            local left = storm and math.max(0,storm.until_turn-cm:turn_number()) or 0
            if left==0 then return "The storm has passed. The Winds cannot fall below Tempestuous." end
            return "Storm of Magic · "..left.." turns left. All armies suffer 5% attrition each turn, ignoring immunity. The Winds will stay at least Tempestuous.", "red"
        elseif key == "reflection" then
            return "Garrison an army at turn end to reflect up to three ordinary units. Copies "..n.."/10. Reserve "..#(s.reserve or {}).."/19."
        elseif key == "looking" and s.released then
            return "The mirror army has left to hunt a Book of Nagash."
        elseif key == "looking" and s.commander then
            return "The mirror Lord and nineteen regiments will emerge as soon as there is room.", "red"
        elseif key == "lastnight" then
            local k = s.story or 0
            local line = k < -10 and "Luna told a story. Half the village fled."
                or k < -5 and "The argument spread to three other taverns."
                or k < 0 and "Nobody liked the bit where the knight died."
                or k == 0 and "Both storytellers fell asleep."
                or k <= 5 and "Somebody bought another round."
                or k <= 10 and "Even the watch stayed for the ending."
                or "Judy told the one about the pig."
            return line .. "  Control " .. string.format("%+d",k), k<0 and "red" or k>0 and "green" or "white"
        elseif key == "peace" then
            if s.must_spawn then return "The Knight is preparing to attack", "red" end
            local need = n<10 and "After ten, the Knight attacks if a Lord of yours is garrisoned here."
                or "Garrison a Lord here and the Knight will attack."
            return "Peaceful turns "..n.."/10. "..need.." Any battle in the province resets the count."
        elseif key == "stocked" and s.goods then
            local value = phase=="emporium" and 6 or 3
            return "Produces "..value.." of each per turn   "..table.concat(s.goods,", ")
        elseif key == "delivery" then
            local left = math.max(0,(s.due or 0)-cm:turn_number())
            return "Next magical item in "..left.." turns, then every ten turns"
        elseif key == "fissure" and s.taint then
            return corruptions[s.taint].." corruption +10 this turn. One random corruption each turn.", "red"
        elseif key == "decision_muster" then
            local price = "Arrears due: 2,000 gold"
            local left = s.started + 5 - cm:turn_number()
            local notice
            if s.pending then
                notice = "A decision awaits you"
            elseif s.retry and s.retry > cm:turn_number() then
                notice = "The quartermaster returns next turn"
            elseif deciding or left < 1 then
                notice = "The quartermaster is due to call"
            else
                local when = left == 1 and "next turn" or "in " .. left .. " turns"
                notice = when .. ", or sooner if you successfully defend this settlement"
            end
            local text = "Pay Parade " .. (notice:match("^%u") and "· " or "") .. notice .. "\n" .. price
            if s.arrears == 1 then
                return text .. "\n1 missed payment. Control −5. Miss another payment for +10 Vampiric corruption.", "red"
            elseif s.arrears == 2 then
                return text .. "\n2 missed payments. Control −5 and +10 additional Vampiric corruption. Refuse again and the company will attack!", "red"
            end
            return text
        elseif key:sub(1,9) == "decision_" then
            if key == "decision_ribs" and s.decided then return false end
            if deciding then return "A decision awaits you" end
            if key == "decision_plaque" then
                if n >= 3 then return false end
                return "An event is triggered after your faction researches 3 technologies (" .. n .. "/3)."
            elseif key == "decision_renderers" and (s.deployed or s.must_spawn) then
                return "Defeat the Troll army to trigger a dilemma."
            elseif key == "decision_runaway" then
                return n.."% chance each turn of a dilemma. Each defensive battle here adds 1 percentage point, up to 100%."
            elseif key == "decision_curios" then
                return "Magical items "..n.."/3. Next in "..math.max(0,(s.due or 0)-cm:turn_number()).." turns. Every five turns until the third triggers a dilemma."
            elseif key == "decision_anvil" then
                return "Units recruited locally in this province: "..n.."/10. The tenth triggers a dilemma."
            elseif key == "decision_workshop" then
                local idle = math.min(idle_limit, cm:turn_number() - (s.work or s.started))
                return "A dilemma is triggered after "..idle_limit.." turns without recruiting artillery in this province ("..
                    idle.."/"..idle_limit..")."
            end
        elseif key == "flasks" then return "Blood flasks filled " .. n .. "/3"
        elseif key == "scrap" then return n .. "% chance at the start of your turn for the Gnoblars to finish their contraption"
        elseif key == "wagons" then
            if deciding then return "Wagons remaining: " .. n end
            return "Each of your victories in this province fills a wagon. (Wagons filled: " .. n .. "/3)"
        elseif key == "exchange_empty" and n > 0 then return false
        elseif key == "road" or key == "lit" then
            if cm:turn_number() < (s.dark_until or 0) then
                if key == "road" then return "Lamps doused. Ambush success +50% here" end
                return "Ambush defence suspended while the road is dark", "white"
            end
        elseif key == "attack" then
            local data = cm:get_saved_value(save_key)
            local lights = data and data.lights
            if s.decided and lights and lights.owner == s.owner and lights.province == r:province_name() then
                local left = lights.expires - cm:turn_number()
                if left > 0 then
                    return "Enemy armies in this province suffer −30 ambush success and −5 Stealth for " ..
                        left .. (left == 1 and " more turn" or " more turns"), "green"
                end
            end
            if s.decided then return false end
            if deciding then return "An enemy is on the road. A decision awaits you." end
        elseif key == "rising" then
            if s.spent or s.request == "investigate" then return false end
            if deciding then return "The Red Crown awaits your decision" end
        elseif key == "investigate" then
            if s.request == "rise" then return false end
            if deciding then return "Your investigator awaits a decision" end
        elseif key == "challenge" then
            if s.host then return "Defeat the Blood Dragon’s army to win the duel.", "red" end
            if s.pending then return "The knight awaits your answer." end
            local left = math.max(batch.challenge_left(s), (s.retry or 0) - cm:turn_number())
            if left == 0 then return "An event will trigger when one of your Lords is in this region." end
            local when = left == 1 and "Next turn" or "In " .. left .. " turns"
            return when .. ", an event will trigger if one of your Lords is in this region."
        elseif key == "hunt" then
            if s.deployed or s.must_spawn then
                local saved = cm:get_saved_value(save_key)
                local hunt = saved and saved.hunts and saved.hunts.cairn
                if hunt and hunt.region == s.key and hunt.owner == s.owner and third.alive(hunt.force) then
                    return "Destroy the Beastlord’s army.", "red"
                end
                return false
            end
        elseif key == "slayer_rank" then
            if r:owning_faction():subculture() ~= third.dwf then return false end
        elseif key == "risk" then
            return third.escape_risk(r) .. "% chance of an event at the start of your turn."
        elseif key == "dinner" then
            if vacancies and vacancies <= 0 then
                return "Cooking has stopped while both places are filled."
            end
            return cooking
        elseif key == "joints" then
            if vacancies and vacancies <= 0 then return false end
            return "An event is triggered after 3 joints have been roasted (" .. n .. "/3)."
        elseif key == "stock" then
            -- Stock is nil until The Late Sitting, then stays numeric even
            -- after the last hire. This also distinguishes the r2.11 saves.
            if s.stock == nil and not s.hired then return false end
            local waiting, total = s.stock or 0, 2 - vacancies
            local line = "Maneaters (Ogre Pistols) " .. total .. "/2\nWaiting " .. waiting .. " · In service " .. (total - waiting)
            if waiting > 0 then
                line = line .. "\nSelect a Lord in this region with room in the army to hire them for free. Normal upkeep applies."
            end
            return line, "green"
        elseif key == "paid" then return collected(n)
        elseif key == "deduction" or key == "refund" then
            if deciding or n >= 2000 then return false end
        elseif key == "relations" then
            if n > 0 then
                local cost = "Diplomatic relations −" .. (10 * n) .. " with Lizardmen"
                return n < 3 and cost .. " (a further −10 per technology researched)" or cost
            end
        elseif key == "silent" then
            if not r:settlement():is_walled_settlement() then return "Restore the settlement walls to regain the guardians.", "red" end
        elseif key == "awaken" then
            if s.awake or not r:settlement():is_walled_settlement() then return false end
        elseif key == "statues" or key == "statues_bows" then
            if r:owning_faction():subculture() ~= third.tmb or not r:settlement():is_walled_settlement() then return false end
        elseif key == "broods" then
            return "Broods ready " .. n .. "/3" .. (n == 3 and " · Pens full" or "")
        elseif key == "hatching" then
            if n == 3 then return false end
            local cost = third.brood_cost(r:development_points())
            if cost then
                return "At maximum Population Surplus, excess Growth produces 1 brood (" ..
                    (s.excess or 0) .. "/" .. cost .. ")."
            end
        elseif key == "appetite" then
            if n == 0 then return false end
            return "Growth −" .. (20 * n) .. " (this province)", "red"
        elseif key == "release" then
            if s.siege or r:garrison_residence():is_under_siege() then return false end
            if n > 0 then return "An event is triggered when this settlement is besieged or assaulted." end
        elseif key == "squig_hire" then
            if r:owning_faction():subculture() ~= third.grn then return false end
            local herd = "Select a Lord in this region to recruit a Squig Herd for 1 brood"
            if third.colossal_in_service(s) then return herd .. ".\nColossal Squig in service 1/1", "green" end
            return herd .. " or a Colossal Squig for 3 broods.", "green"
        elseif key == "tolls" then return "Tolls heard " .. n .. "/13"
        elseif key == "tenth" and (n >= 10 or deciding) then return false
        elseif key == "ring" and n >= 12 then return false
        elseif key == "receipts" then
            local gold = tostring(13 * math.floor(corruption(r, "skaven"))):gsub("^(%d)(%d%d%d)$", "%1,%2")
            return "Income +" .. gold .. " gold per turn"
        elseif key == "prophecy" then
            if s.deployed or s.must_spawn then return "Destroy the invading army and hold this settlement.", "red" end
            if deciding then return "The prophet awaits your decision" end
        elseif key == "eggs" then return "Eggs hatched " .. n .. "/3"
        elseif key == "hatchlings" then
            if n >= 2 then return false end
            if n == 1 then return "The second hatch adds a Feral Wyvern to the garrison, +3 Exotic Animals, −15 growth and −3 Control" end
        elseif key == "mammoth" then
            if r:owning_faction():subculture() ~= "wh_dlc08_sc_nor_norsca" then return false end
            return "Unit capacity: +1 for Soulcrusher (War Mammoth)", "green"
        elseif key == "divers" then
            local uses = r:owning_faction():subculture() == third.grn and 3 or 2
            return "Doom Diver Strikes ×" .. uses .. " per battle for your armies in this province"
        elseif key == "guard" then
            return "Grave Guard mustered " .. n .. "/4" .. (n < 4 and "   One regiment per turn" or "")
        elseif key == "roll_call" or key == "pyre" then
            local counts = r:owning_faction():subculture() == "wh_main_sc_vmp_vampire_counts"
            if key == "pyre" then
                if counts then return false end
                return
            end
            local when = n < 4 and "the turn after the fourth regiment arrives" or "at the start of your next turn"
            if counts then return "The Grave Guard join your garrison permanently " .. when end
            return "A hostile army will rise " .. when .. "!", "red"
        elseif key == "places" then
            return "Places filled " .. n .. "/12. Each turn, +1 place, +1 for owning a farm or pasture and +1 for having an army in this province."
        elseif key == "feast" then
            local feast = "Every 12 places, your armies in this province recover 10% strength. Spare places carry over."
            if phase == "maw" then return "One-off events at 3 and 6 places. " .. feast end
            if not s.horn then return "One-off event at 6 places. " .. feast end
            if s.fed then return "The Maw once per battle. " .. feast, "green" end
            return feast
        elseif key == "trade" then return "+" .. fourth.trade_share(r:owning_faction()) .. " gold per turn (10% of factionwide trade)"
        elseif key == "convoy" then
            if deciding then return "The last convoy awaits your decision" end
            if s.found or fourth.no_slavers() then return "End a turn here with one of your Lords. A dilemma follows next turn and that Lord can gain a trait." end
        elseif key == "chivalry" then
            if r:owning_faction():subculture() == "wh_main_sc_brt_bretonnia" then return "Chivalry +2 per turn" end
            return false
        elseif key == "brew" then
            if r:owning_faction():subculture() == fifth.nurgle then
                return "Infections +" .. (phase == "strain" and 200 or 100) .. " per turn", "green"
            end
            return "Growth −40 in this province", "red"
        elseif key == "champions" then
            if n == 2 then return "Melee infantry trained: 2/3. The next recruit is a champion!" end
            return "Melee infantry trained: " .. n .. "/3"
        elseif key == "prize" then
            if s.winner then return false end
        elseif key == "taint" and corruptions[s.taint] then
            local chapter = phase == "chapter"
            return corruptions[s.taint] .. " corruption " .. (chapter and "−8" or "+5") .. " per turn", chapter and "green" or "red"
        elseif key == "favours" then return "Enemy field armies destroyed " .. n .. "/3"
        elseif key == "voice" then
            if deciding then return "The shrine awaits your answer" end
            if n >= 3 then return "End a turn here with one of your Lords to trigger the dilemma next turn. That Lord will gain a permanent trait." end
        end
    end

    local timer = "ulu_building_tooltips"
    local keys, colours = {}, {}
    -- WH3 caches the grey/active state of contextual entries across hovers.
    -- Re-read the condition without asking the campaign to rebuild the slot.
    local function enabled(key, s, r)
        -- Once triggered, a decision or defence survives changes to the original condition.
        if key and (s.pending or s.request) and (key:sub(1,9) == "decision_" or key == "prophecy") then
            return true
        end
        if key == "decision_loaf" then return r:public_order() >= 25
        elseif key == "decision_caps" then return r:development_points() >= 4
        elseif key == "decision_cauldron" then return corruption(r, "nurgle") >= 50
        elseif s.kind == "loaf" and not key then
            -- The only other conditional row is the native extra Control.
            return r:public_order() < -50
        elseif key == "winds" then return corruption(r, "tzeentch") >= 50
        elseif key == "lit" then return r:public_order() >= 50
        elseif key == "rampage" or key == "breach" or key == "tunnel" then return corruption(r, "skaven") >= 100
        elseif key == "faith" then return r:public_order() < 0
        elseif key == "prophecy" then
            if s.deployed or s.must_spawn then return true end
            return r:public_order() >= 100 and cm:get_total_corruption_value_in_region(r) == 0
        end
    end

    -- Native Control sorts before stronger Winds. Move the complete Winds row
    -- above both penalties here, without changing the shared effect priorities.
    local function group_winds(list)
        local penalties = {}
        for i = 0, list:ChildCount() - 1 do
            local row = UIComponent(list:Find(i))
            if row:Visible() and row:Id():match("^building_info_generic_entry") then
                local text = row:GetStateText()
                -- A red notice can itself be wrapped in the game's green tag.
                if text:match("%[%[col:red%]%]") then
                    penalties[#penalties + 1] = row
                elseif #penalties == 2 and text:match("%[%[col:green%]%]") then
                    local x, y = row:Position()
                    local _, top = penalties[1]:Position()
                    if y <= top then return end -- Already grouped on a previous hover.
                    local _, height = row:Bounds()
                    row:MoveTo(x, top)
                    for _, penalty in ipairs(penalties) do
                        local px, py = penalty:Position()
                        penalty:MoveTo(px, py + height)
                    end
                    return
                end
            end
        end
    end

    local function refresh(list, s, r, vacancies)
        for i = 0, list:ChildCount() - 1 do
            local row = UIComponent(list:Find(i))
            if row:Visible() then
                local id = row:Id()
                if id:match("^building_info_contextual_effect_entry") then
                    local children = find_uicomponent(row, "effect_list")
                    if children then
                        if s.kind == "prophet" and (s.pending or s.request or s.deployed or s.must_spawn) then
                            local heading = find_uicomponent(row, "tx_effect_requirement")
                            if heading and heading:GetStateText():match("100 Control") then
                                heading:SetVisible(false)
                            end
                        end
                        refresh(children, s, r, vacancies)
                    end
                else
                    local text = row:GetStateText()
                    if s.kind == "muster" and text:match("Recruitment capacity:") then
                        text = text:gsub("Recruitment capacity:", "Global recruitment capacity:", 1)
                        row:SetStateText(text)
                    end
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
                    if key then
                        local display, colour = value(key, s, r, vacancies)
                        if display == false then
                            row:SetVisible(false)
                        elseif display then
                            local detail = text:match("%[%[img:icon_tooltip_available%]%]%[%[/img%]%]") or ""
                            if key == "tolls" and detail ~= "" then
                                local level = math.floor(corruption(r, "skaven"))
                                local odds = common.get_localised_string("effects_additional_tooltip_details_localised_description_" .. tooltip_keys[key])
                                row:SetTooltipText("Skaven corruption " .. level .. "/100\n" .. odds, true)
                            end
                            if key == "decision_workshop" and (s.pending or s.request) and detail ~= "" then
                                row:SetTooltipText("", true)
                                detail = ""
                            end
                            local painted = "[[col:" .. (colour or colours[key]) .. "]]" .. display .. "[[/col]]" .. detail
                            if text ~= painted then row:SetStateText(painted) end
                            keys[painted] = key
                        end
                    end
                end
            end
        end
    end

    -- The regional popup prints %n without grouping and colours it green.
    -- Only repaint the Bridge account row, leaving other regional effects alone.
    local function account_popup(root, s)
        local popup = root:Find("TechTooltipPopup")
        if not popup then return end
        popup = UIComponent(popup)
        if not popup:Visible() then return end
        local row = find_uicomponent(popup, "effects_list", "building_info_generic_entry0")
        if not row or not row:Visible() then return end
        local text = row:GetStateText()
        if text:match("Gold collected [%d,]+/2,000") then
            local display = "[[col:yellow]]" .. collected(s.count) .. "[[/col]]"
            if text ~= display then row:SetStateText(display) end
        end
    end

    local function render()
        local data = cm:get_saved_value(save_key)
        if not data or not tooltip_keys or not core:is_ui_created() then return end
        local root = core:get_ui_root()
        if not is_uicomponent(root) then return end
        local list = find_uicomponent(root, "settlement_panel", "settlement_list")
        if not list or not list:Visible() then return end
        for i = 0, list:ChildCount() - 1 do
            local town = UIComponent(list:Find(i))
            local s = data.sites[town:Id():match("^CcoCampaignSettlement(.+)$")]
            if s and town:Visible() then
                if s.phase == "arrears" then account_popup(root, s) end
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
                                if effects and r then
                                    if s.phase == "caps" or s.phase == "growers" then group_winds(effects) end
                                    -- The three Kitchen rows share one count of the owner's fielded units.
                                    refresh(effects, s, r, s.phase == "regulars" and third.vacancies(s))
                                end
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
                    if key == "dinner" then cooking = text:match("^%[%[col:%a+%]%](.*)%[%[/col%]%]$") end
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
