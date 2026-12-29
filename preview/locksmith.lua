-- A battle-local latch. Native phases handle duration, stats and Rampage.
-- A health condition alone would put the cage back on after regeneration.
local function prepare()
    local chained = {}
    for i = 1, bm:num_alliances() do
        for j = 1, bm:num_armies_in_alliance(i) do
            for k = 0, bm:num_reinforcing_armies_for_army_in_alliance(i, j) do
                local units = bm:get_scriptunits_for_army(i, j, k > 0 and k or nil)
                if units then
                    for n = 1, units:count() do
                        local u = units:item(n).unit
                        if u:type() == "ulu_skv_mon_locksmith" then
                            u:disable_special_ability("ulu_lock_pens", true)
                            chained[#chained + 1] = u
                        end
                    end
                end
            end
        end
    end
    if #chained == 0 then return end
    local function check_irons()
        for n = #chained, 1, -1 do
            local u = chained[n]
            if u:is_deployed() and u:number_of_men_alive() > 0 then
                local health = u:unary_hitpoints()
                if health > 0 and health < .5 then
                    u:disable_special_ability("ulu_lock_irons", true)
                    u:disable_special_ability("ulu_lock_pens", false)
                    table.remove(chained, n)
                end
            end
        end
        if #chained == 0 then bm:remove_process("ulu_check_irons") end
    end
    bm:repeat_callback(check_irons, 200, "ulu_check_irons")
end
bm:register_phase_change_callback("Deployment", prepare)
