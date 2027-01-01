-- Only a character's first recruitment can earn a lesson. A family member
-- survives disbanding, re-recruitment and recovery even if the character CQI changes.
do
    local function identity(c)
        local member = c:family_member()
        if member and not member:is_null_interface() then
            return tostring(member:command_queue_index())
        end
    end

    function batch.remember_serving()
        local data = state()
        if data.served then return end
        data.served = {}
        each(cm:model():world():faction_list(), function(f)
            each(f:character_list(), function(c)
                if (c:has_region() or c:is_wounded()) and (cm:char_is_general(c) or cm:char_is_agent(c)) then
                    local id = identity(c)
                    if id then data.served[id] = true end
                end
            end)
        end)
    end

    function batch.teach(c)
        if not c:has_region() or c:is_wounded() then return end
        local role = cm:char_is_general(c) and "lord" or cm:char_is_agent(c) and "hero"
        if not role then return end
        local id, seen = identity(c), state().served
        if not id or seen[id] then return end
        seen[id] = true
        local faction, province = c:faction():name(), c:region():province_name()
        for _, lesson in ipairs(batch.lessons) do
            local trait = lesson[role]
            if trait then
                local s, home = batch.current(lesson.kind)
                if s and s.phase == lesson.phase and s.owner == faction
                    and home:province_name() == province and not c:has_trait(trait) then
                    cm:force_add_trait(cm:char_lookup_str(c), trait, true, 1)
                end
            end
        end
    end
end

-- One regional source reaches the owner's supplying towns across the province.
-- Repeating a province effect at every town multiplies charge and Leadership.
-- The game stores the stats on each local order, including across site loss.
function batch.stop_training(s)
    if batch.orders[s.phase] then
        cm:remove_effect_bundle_from_region("ulu_training_" .. s.phase, s.key)
    end
end

function batch.train_here(s, home)
    local rows = batch.orders[s.phase]
    if not rows then return end
    local key = "ulu_training_" .. s.phase
    if home:has_effect_bundle(key) then return end
    local b = cm:create_new_custom_effect_bundle(key)
    b:set_duration(0)
    for _, row in ipairs(rows) do b:add_effect(row[1], "region_to_province_own_unseen", row[2]) end
    cm:apply_custom_effect_bundle_to_region(b, home)
end

-- WH3 can cache offers across site changes and share a card between unlike orders.
-- Describe the current local offer without editing the card, queue or costs.
do
    local id = "ulu_training_details"
    local function detail(s)
        local title = common.get_localised_string("building_chains_encyclopedia_name_ulu_" .. s.phase)
        local line = common.get_localised_string("ulu_order_" .. s.phase)
        if line and line ~= "" and title and title ~= "" then
            if s.phase == "pit" then line = line:gsub("%%d", tostring(s.count)) end
            return title, "[[col:green]]" .. line .. "[[/col]]"
        end
    end
    local function offer(key)
        local selected = cm:get_campaign_ui_manager():get_char_selected_cqi()
        local lord = selected and selected > 0 and cm:get_character_by_cqi(selected)
        if not lord or lord:is_null_interface() or not lord:has_region() or lord:is_at_sea() then return end
        local region, faction = lord:region(), cm:get_local_faction_name(true)
        if lord:faction():name() ~= faction or region:owning_faction():name() ~= faction then return end
        local lines, name, value = {}
        each(region:province():regions(), function(r)
            local s = state().sites[r:name()]
            local group = s and s.owner == faction and batch.offers[s.phase]
            if group and (group == "all" or batch.trainees[group][key]) and active(s) then
                local title, text = detail(s)
                if title then
                    name, value = title, text
                    lines[#lines+1] = "[[col:yellow]]" .. title .. "[[/col]]\n" .. text
                end
            end
        end)
        if #lines == 1 then return name, value end
        if #lines > 1 then return common.get_localised_string("ulu_training_title"), table.concat(lines, "\n") end
    end

    -- WH3 recycles and overwrites recruitable cards on every change to the
    -- queue. Writing their tooltips can crash on cancellation. Give the note
    -- its own stock tooltip frame instead, clear of the queue and cost icons.
    local function hide()
        if not core:is_ui_created() then return end
        local box = find_uicomponent(core:get_ui_root(), id)
        if box and box:Visible() then
            box:RemoveTopMost()
            box:SetVisible(false)
        end
    end
    local function show(root, panel, name, value)
        if not value then return hide() end
        local box, made = core:get_or_create_component(id, "ui/common ui/tooltip_centred_title_and_text", root)
        local title, text = find_uicomponent(box, "dy_title"), find_uicomponent(box, "dy_text")
        if made then
            box:SetDockingPoint(1)
            box:SetInteractive(false)
            title:SetInteractive(false)
            text:SetInteractive(false)
            box:PropagatePriority(1000)
        end
        if title:GetStateText() ~= name then title:SetStateText(name, "") end
        if text:GetStateText() ~= value then text:SetStateText(value, "") end
        local x, y = panel:Position()
        local w, h = box:Dimensions()
        local width = panel:Dimensions()
        local left, top = x + math.floor((width - w) / 2), y - h - 28
        -- Encampment adds a second row above the local offers. At large
        -- scales a multi-site note can no longer fit below the treasury.
        if top < 56 then
            local sw, sh = root:Dimensions()
            left = math.max(0, math.min(x + width + 12, sw - w - 12))
            top = math.max(0, math.min(math.max(56, y), sh - h - 12))
        end
        local old_x, old_y = box:GetDockOffset()
        if old_x ~= left or old_y ~= top then box:SetDockOffset(left, top) end
        if made or not box:Visible() then
            box:SetVisible(true)
            box:RegisterTopMost()
        end
    end
    -- Native cards do not consistently emit ComponentMouseOn. Poll only the
    -- open local list and keep no pointers to the game's UICs between frames.
    local function render()
        if not core:is_ui_created() then return end
        local root = core:get_ui_root()
        if not is_uicomponent(root) then return end
        local panel = find_uicomponent(root, "recruitment_options")
        if panel then third.label_cairn(panel) end
        local list = panel and find_uicomponent(panel, "local1", "unit_list", "list_box")
        if list and list:VisibleFromRoot() then
            for i = 0, list:ChildCount() - 1 do
                local card = UIComponent(list:Find(i))
                if card:CurrentState() == "hover" and not card:IsDisabled() then
                    local key = card:Id():match("^(.+)_recruitable$")
                    if key then return show(root, panel, offer(key)) end
                end
            end
        end
        hide()
    end
    function batch.order_tips()
        if not real_timer or not UIComponent then return end
        local timer, running = "ulu_training_offers", false
        local function panel(c) return c.string == "units_recruitment" end
        core:add_listener(timer .. "_open", "PanelOpenedCampaign", panel, function()
            render()
            if not running then
                running = true
                real_timer.register_repeating(timer, 125)
            end
        end, true)
        core:add_listener(timer, "RealTimeTrigger", function(c) return running and c.string == timer end, render, true)
        core:add_listener(timer .. "_close", "PanelClosedCampaign", panel, function()
            if running then real_timer.unregister(timer) end
            running = false
            hide()
        end, true)
    end
end
