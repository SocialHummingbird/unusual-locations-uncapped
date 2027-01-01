-- WH3 displays the passive's melee requirement but can still apply its aura
-- out of combat. Gate the source. The engine handles range, targets and stats.
-- Summons arrive after deployment. A death in the same tick can leave the
-- army count unchanged, so check the last unit as well as the count.
local function listen_for_encore()
    local sizes, last, tracked, known = {}, {}, {}, {}
    local function update()
        local now = bm:time_elapsed_ms()
        local alliances = bm:alliances()
        for i = 1, alliances:count() do
            local armies = alliances:item(i):armies()
            for j = 1, armies:count() do
                local army = armies:item(j)
                local units, id = army:units(), army:unique_id()
                local count = units:count()
                local tail = count > 0 and units:item(count):unique_ui_id()
                if sizes[id] ~= count or last[id] ~= tail then
                    sizes[id], last[id] = count, tail
                    for k = 1, count do
                        local u = units:item(k)
                        if u:type() == "ulu_wef_inf_spectral_wardancers" and not known[u:unique_ui_id()] then
                            known[u:unique_ui_id()] = true
                            tracked[#tracked + 1] = {unit=u}
                        end
                    end
                end
            end
        end
        for i = #tracked, 1, -1 do
            local entry = tracked[i]
            local u = entry.unit
            if u:number_of_men_alive() == 0 then
                table.remove(tracked, i)
            else
                local deployed = u:is_deployed()
                if deployed and not entry.expires then entry.expires = now + 60000 end
                local expired = entry.expires and now >= entry.expires
                local engaged = deployed and not expired and u:is_in_melee()
                if engaged ~= entry.engaged then
                    u:disable_special_ability("ulu_captivating_dance", not engaged)
                    entry.engaged = engaged
                end
                -- Both unbinding damage and individual model removal can
                -- leave fighters in melee. End just this unit after its aura.
                if expired then
                    local controller = u:army():create_unit_controller()
                    controller:add_units(u)
                    controller:take_control()
                    controller:kill()
                    table.remove(tracked, i)
                end
            end
        end
    end
    bm:repeat_callback(update, 100, "ulu_loec_contact")
end
bm:register_phase_change_callback("Deployed", listen_for_encore)
