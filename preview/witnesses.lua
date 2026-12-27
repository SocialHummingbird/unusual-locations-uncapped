-- Battle only. The decoy has a different type, so neither its health nor its
-- death can frighten the regiment. Reserves count only after deployment.
local function muster()
    local groups={}
    for i=1,bm:num_alliances() do
        local goats,guards={},{}
        for j=1,bm:num_armies_in_alliance(i) do
            for k=0,bm:num_reinforcing_armies_for_army_in_alliance(i,j) do
                local units=bm:get_scriptunits_for_army(i,j,k>0 and k or nil)
                if units then
                    for n=1,units:count() do
                        local u=units:item(n).unit
                        if u:type()=="ulu_unslain_goat" then goats[#goats+1]=u
                        elseif u:type()=="ulu_bst_inf_witnesses" then guards[#guards+1]=u end
                    end
                end
            end
        end
        if #guards>0 then
            for _,u in ipairs(guards) do
                for _,key in ipairs({"witness","protect","revenge"}) do
                    u:disable_special_ability("ulu_power_"..key,true)
                end
                u:disable_special_ability("wh_main_unit_passive_frenzy",true)
            end
            if #goats>0 then groups[#groups+1]={goats=goats,guards=guards} end
        end
    end
    if #groups==0 then return end
    local function watch()
        for _,g in ipairs(groups) do
            local alive,hurt=false,false
            for _,u in ipairs(g.goats) do
                if u:is_deployed() and u:number_of_men_alive()>0 and u:unary_hitpoints()>0 then
                    alive=true
                    hurt=hurt or u:unary_hitpoints()<.5
                end
            end
            if g.alive~=alive then
                for _,u in ipairs(g.guards) do
                    u:disable_special_ability("ulu_power_witness",not alive)
                    if g.alive and not alive and not g.avenged then
                        u:disable_special_ability("ulu_power_revenge",false)
                    end
                end
                if g.alive and not alive then g.avenged=true end
                g.alive=alive
            end
            if hurt and not g.hurt then
                g.hurt=true
                for _,u in ipairs(g.guards) do
                    u:disable_special_ability("ulu_power_protect",false)
                    u:disable_special_ability("wh_main_unit_passive_frenzy",false)
                end
            end
        end
    end
    watch()
    bm:repeat_callback(watch,500,"ulu_watch_the_general")
end
bm:register_phase_change_callback("Deployment",muster)
