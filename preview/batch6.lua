-- The slot belongs to the minor-cult manager. Army allegiance always follows
-- the settlement owner, even when the rest of the province is divided.
do
    local current = batch.current
    local provincial = {renderers=true, gallows=true, waystone=true, riddle=true, cellars=true}
    local region_bundle = {inn="lastnight", curios="goods", waystone="rift", door="threshold"}
    local winds = "wh3_main_effect_winds_of_magic_pool_cap"
    local move = "wh_main_effect_force_all_campaign_movement_range"
    local resources = {"Dyes","Furs","Iron","Pottery","Salt","Spices","Timber","Wine"}
    local taints = {"chaos","khorne","nurgle","skaven","slaanesh","tzeentch","vampiric"}
    local trinkets = {"weapon_sword_of_might","weapon_gold_sigil_sword","weapon_sword_of_strife",
        "weapon_ogre_blade","weapon_giant_blade","weapon_sword_of_bloodshed",
        "armour_enchanted_shield","talisman_talisman_of_protection"}
    local function gift(f, rare)
        local k = trinkets[rare and cm:random_number(6,5) or cm:random_number(#trinkets)]
        cm:force_add_ancillary(f:faction_leader(), "wh_main_anc_"..k, true, true)
    end

    local function research(owner,key,amount)
        local b = cm:create_new_custom_effect_bundle("ulu_"..key)
        b:set_duration(10)
        b:add_effect("wh_main_effect_technology_research_points","faction_to_faction_own",amount)
        cm:apply_custom_effect_bundle_to_faction(b,cm:get_faction(owner))
    end

    local function toggle(mf,key,rows)
        local applied=mf:has_effect_bundle("ulu_"..key)
        if rows and not applied then
            local b=cm:create_new_custom_effect_bundle("ulu_"..key)
            b:set_duration(0)
            for _,e in ipairs(rows) do b:add_effect(e[1],e[3] or "force_to_force_own",e[2]) end
            cm:apply_custom_effect_bundle_to_force(b,mf)
        elseif applied and not rows then
            cm:remove_effect_bundle_from_force("ulu_"..key,mf:command_queue_index())
        end
    end
    local ammunition={{"wh_main_effect_force_stat_ammunition",100}}
    local function guns(r,on)
        if r:is_abandoned() then return end
        local mf=r:garrison_residence():armed_citizenry_army()
        if mf and not mf:is_null_interface() then toggle(mf,"cellar_shot",on and ammunition) end
    end
    local effects = {
        fat={{"wh2_main_effect_ability_enable_regeneration",1},{"wh_main_effect_force_stat_fire_resistance",-25}},
        lost={{winds,-30}}, found={{winds,40}}, noose={{ambush,10}},
        -- Arcane Mirth's +0.2 phase goes on the commander just once.
        bickering={{winds,20},{"wh3_main_effect_ability_enable_arcane_mirth",1,lord_scope}},
    }
    function sixth.refresh(c)
        if not state().travellers then return end
        local mf=c:military_force()
        local r=c:has_region() and c:region()
        local function nearby(key, friendly)
            if not r then return end
            local s,home=current(key)
            if s and home:province_name()==r:province_name() then
                local owner=home:owning_faction()
                if not friendly or c:faction():name()==s.owner or c:faction():allied_with(owner) then return s end
            end
        end
        toggle(mf,"fat",nearby("renderers") and effects.fat)
        toggle(mf,"noose",nearby("gallows",true) and effects.noose)
        toggle(mf,"bickering",nearby("riddle",true) and effects.bickering)
        local stone=nearby("waystone")
        local val=stone and (stone.phase=="waystone" and effects.lost or stone.phase=="fissure" and effects.found)
        if val and mf:has_effect_bundle("ulu_stone_winds") and state().stone_phase~=stone.phase then
            toggle(mf,"stone_winds",false)
        end
        toggle(mf,"stone_winds",val)
        local cellar=nearby("cellars",true)
        toggle(mf,"cellar_shot",cellar and cellar.key==r:name() and c:in_settlement() and ammunition)
    end

    local function supplies(s,r)
        local rows={}
        for _,k in ipairs(s.goods) do
            rows[#rows+1]={"wh_main_effect_region_resource_"..k:lower().."_production",
                           "region_to_region_own",s.phase=="curios" and 3 or 6}
        end
        region_effect(r,"goods",0,rows)
    end
    local function story(s,r)
        s.story=cm:random_number(31)-16
        region_effect(r,"lastnight",0,{{"wh_main_effect_public_order_base","region_to_province_own",s.story}})
    end
    local function leak(s,r)
        s.taint=taints[cm:random_number(#taints)]
        -- The engine decrements a one-turn regional bundle after FactionTurnStart.
        -- Replace the previous draw here and let removal clean up the last one.
        cm:remove_effect_bundle_from_region("ulu_rift",s.key)
        region_effect(r,"rift",0,{{"wh3_main_effect_corruption_"..s.taint.."_buildings_bad","region_to_region_own",10}})
    end
    function sixth.start(s,r)
        if s.kind=="curios" then
            local bag={unpack(resources)}
            s.goods,s.due={},s.started+5
            for i=1,3 do s.goods[i]=table.remove(bag,cm:random_number(#bag)) end
            supplies(s,r)
        elseif s.kind=="inn" then story(s,r)
        elseif s.kind=="harpies" then s.count=3
        elseif s.kind=="runaway" then s.count=2 end
        if provincial[s.kind] then
            state().travellers=true
            if s.kind=="cellars" then guns(r,true) end
            refresh_province(r)
        end
    end
    function sixth.remove(s)
        if region_bundle[s.kind] then cm:remove_effect_bundle_from_region("ulu_"..region_bundle[s.kind],s.key) end
        if provincial[s.kind] then
            local r=cm:get_region(s.key)
            if s.kind=="cellars" then guns(r,false) end
            refresh_province(r)
        end
        if s.kind=="giant" or s.kind=="blackgrail" then
            for _,id in ipairs(s.delayed_armies or {}) do
                local mf=cm:get_military_force_by_cqi(id)
                local key=s.kind=="giant" and "ulu_blocked_road" or "ulu_vow"
                if mf and not mf:is_null_interface() and mf:has_effect_bundle(key) then
                    cm:remove_effect_bundle_from_force(key,id)
                end
            end
            s.delayed_armies={}
        end
        if s.kind=="renderers" or s.kind=="blackgrail" then
            local hunts=state().hunts
            if hunts then hunts[s.kind]=nil end
        end
    end
    local function harm(mf,amount)
        each(mf:unit_list(),function(u)
            local hp=u:percentage_proportion_of_full_strength()
            local target=math.max(u:uses_hitpoints_in_campaign() and 1 or hp*0.501,hp-amount)
            if hp>target then cm:set_unit_hp_to_unary_of_maximum(u,target/100) end
        end)
    end
    function sixth.begin(f)
        local giant=current("giant")
        local knight,road=current("blackgrail")
        local roost=current("harpies")
        if not (giant or knight or roost) then return end
        each(f:military_force_list(),function(mf)
            if not mf:has_general() or mf:is_armed_citizenry() then return end
            local c=mf:general_character()
            if not c:has_region() then return end
            local r=c:region()
            local function block(s,key,n)
                force_effect(c,key,1,{{move,n}})
                s.delayed_armies=s.delayed_armies or {}
                local id=mf:command_queue_index()
                for _,k in ipairs(s.delayed_armies) do if k==id then return end end
                s.delayed_armies[#s.delayed_armies+1]=id
            end
            if giant and giant.phase=="giant" and r:name()==giant.key then block(giant,"blocked_road",-25) end
            if knight and knight.phase~="blackgrave" and r:province_name()==road:province_name() then
                block(knight,"vow",-50)
            end
            if roost and c:is_besieging() and r:name()==roost.key then harm(mf,8) end
        end)
    end
    local function deploy(s,r)
        s.must_spawn=true
        fourth.deploy(s,r)
    end
    function sixth.tick(s,r,turn)
        local p=s.phase
        if s.must_spawn and (p=="renderers" or p=="runaway") then
            deploy(s,r)
        elseif p=="giant" and cm:model():random_percent(5) then offer(s,r,p)
        elseif p=="renderers" and not s.deployed and cm:model():random_percent(3) then deploy(s,r)
        elseif p=="waystone" and cm:get_total_corruption_value_in_region(r)==0 then offer(s,r,p)
        elseif p=="fissure" then leak(s,r)
        elseif p=="curios" or p=="emporium" then
            local keep=p=="emporium"
            cm:treasury_mod(s.owner,keep and -300 or -200)
            if turn>=s.due and (keep or s.count<3) then
                gift(r:owning_faction())
                s.count=s.count+1
                s.due=turn+(keep and 10 or 5)
                if not keep and s.count==3 then offer(s,r,p) else incident(r,"boiling") end
            end
        elseif p=="gallows" and r:public_order()>=50 then offer(s,r,p)
        elseif p=="runaway" and cm:model():random_percent(s.count) then offer(s,r,p)
        elseif p=="chained" then cm:treasury_mod(s.owner,-50)
        elseif p=="smiths" then cm:treasury_mod(s.owner,-100)
        elseif p=="inn" then story(s,r)
        elseif p=="blackgrail" then
            if not s.fought or s.fought<turn-1 then s.count=math.min(10,s.count+1) end
            if s.count==10 then
                local ready=false
                each(r:characters_in_region(),function(c)
                    if c:faction():name()==s.owner and cm:char_is_general_with_army(c) and c:in_settlement() then ready=true end
                end)
                if ready then deploy(s,r) end
            end
        end
    end

    sixth.choices={giant=true,renderers=true,waystone=true,curios=true,gallows=true,runaway=true,anvil=true,door=true,riddle=true}
    function sixth.choose(s,r,event,choice)
        if s.phase~=event then return true end
        local first,f=choice==0,r:owning_faction()
        if event=="giant" then
            if first then
                if not transform(s,"fed") then return false end
            else
                if f:treasury()<500 or not close(s) then return false end
                cm:treasury_mod(s.owner,-500)
                research(s.owner,"memories",20)
            end
            if first then sixth.remove(s) end
        elseif event=="renderers" then
            if first then
                if not close(s) then return false end
                cm:treasury_mod(s.owner,10000)
            else
                if f:treasury()<2000 or not transform(s,"kettles") then return false end
                cm:treasury_mod(s.owner,-2000)
            end
        elseif event=="waystone" then
            if not transform(s,first and "restored" or "fissure") then return false end
            refresh_province(r)
            state().stone_phase=s.phase
            if not first then leak(s,r) end
        elseif event=="curios" then
            if first then
                if not transform(s,"emporium") then return false end
                s.due=cm:turn_number()+10
                supplies(s,r)
            else
                if not close(s) then return false end
                gift(f,true)
            end
        elseif event=="gallows" then
            if first then return close(s) end
            if not transform(s,"haunted") then return false end
            refresh_province(r)
        elseif event=="runaway" then
            if first then return transform(s,"chained") end
            deploy(s,r)
        elseif event=="anvil" then
            if first then return transform(s,"smiths") end
            if not close(s) then return false end
            gift(f,true)
        elseif event=="door" then
            if choice==2 then return transform(s,"untouched") end
            if first then
                local c=cm:get_character_by_cqi(s.visitor)
                if not c or c:is_null_interface() or c:is_wounded() or c:faction():name()~=s.owner then
                    s.visitor=nil
                    return true
                end
                if not close(s) then return false end
                local lookup=cm:char_lookup_str(c)
                cm:add_agent_experience(lookup,5,true)
                cm:force_add_trait(lookup,"ulu_beyond",true,1)
            else
                if not transform(s,"sealed") then return false end
                region_effect(r,"threshold",0,{{"wh_main_effect_agent_action_success_chance_enemy_building","ulu_dragnet",-30}})
            end
        elseif event=="riddle" then
            if not first then return transform(s,"befuddled") end
            if not s.horror then
                local x,y=cm:find_valid_spawn_location_for_character_from_settlement(s.owner,s.key,false,true,9)
                if not x or x<0 then return false end
                local hero=cm:create_agent(s.owner,"runesmith","wh3_main_tze_iridescent_horror_tzeentch",x,y,true)
                if not hero or hero:is_null_interface() then return false end
                s.horror=hero:command_queue_index()
                cm:change_character_custom_name(hero,"Exalted Horror","","","")
                local lookup=cm:char_lookup_str(hero)
                cm:add_agent_experience(lookup,math.max(0,15-hero:rank()),true)
                cm:force_add_trait(lookup,"ulu_nearly",true,1)
            end
            if not close(s) then return false end
            research(s.owner,"answers",-100)
        end
        return true
    end

    -- The raid service records the army ID when the force is created. A
    -- released cannon's right belongs to the releasing faction even if the
    -- settlement is lost. The other two encounters still require their site.
    sixth.raids={runaway="unleashed",renderers="trolls",blackgrail="insult"}
    function sixth.victory(kind,hunt,victor)
        local s,r=current(kind)
        if kind=="runaway" then
            if victor then
                fourth.award({kind=kind,owner=hunt.owner})
                local place=cm:get_region(hunt.region)
                if not place:is_abandoned() and place:owning_faction():name()==hunt.owner then incident(place,"damnation") end
            end
            return
        end
        if not s or s.key~=hunt.region or s.owner~=hunt.owner then return end
        if kind=="renderers" then
            if victor then offer(s,r,"renderers") else s.deployed=nil end
        elseif kind=="blackgrail" then
            if not transform(s,victor and "blackgrave" or "blackgrail") then
                hunt.victor=victor
                state().hunts[kind]=hunt
                return
            end
            s.count,s.deployed=0,nil
            sixth.remove(s)
            if victor then incident(r,"grave") end
        end
    end

    function sixth.battle(pb,r,turn)
        local k,road=current("blackgrail")
        if k and k.phase=="blackgrail" and road:province_name()==r:province_name() then
            k.count,k.fought,k.must_spawn=0,turn,nil
        end
        local s=state().sites[r:name()]
        if not s or not (s.kind=="harpies" or s.phase=="runaway") or not active(s) then return end
        if not cm:pending_battle_cache_faction_is_defender(s.owner)
            or not (pb:has_contested_garrison() or pb:siege_battle() or pb:battle_type()=="settlement_standard") then return end
        if s.kind=="harpies" then
            if s.count<6 and cm:pending_battle_cache_faction_won_battle(s.owner)
                and transform(s,"harpies"..(s.count+1)) then s.count=s.count+1 end
        else s.count=math.min(100,s.count+1) end
    end

    -- Cache the attacker before the raze decision deletes the foreign slot.
    function sixth.pending(pb)
        local s,r=current("cellars")
        state().powder=nil
        if not s then return end
        guns(r,true)
        if not pb:has_contested_garrison() or not pb:has_attacker() then return end
        local a=pb:attacker()
        if a:has_military_force() and pb:region_data():region():name()==s.key then
            state().powder={key=s.key,force=a:military_force():command_queue_index(),owner=s.owner,turn=cm:turn_number()}
        end
    end
    local function blast(ctx,razed)
        if not state().powder and not current("cellars") then return end
        local r,c=ctx:garrison_residence():region(),ctx:character()
        if not c:has_military_force() then return end
        local mf=c:military_force()
        local charge=state().powder
        local s=current("cellars")
        if not charge and s and s.key==r:name() then
            charge={key=s.key,owner=s.owner,turn=cm:turn_number(),force=mf:command_queue_index()}
        end
        if not charge or charge.key~=r:name() or charge.turn~=cm:turn_number()
            or charge.force~=mf:command_queue_index() or c:faction():name()==charge.owner then return end
        state().powder=nil
        if s and s.key==charge.key then close(s) end
        if razed then
            local lookup=cm:char_lookup_str(c)
            cm:callback(function()
                local army=cm:get_military_force_by_cqi(charge.force)
                if army and not army:is_null_interface() and army:has_general()
                    and cm:char_lookup_str(army:general_character())==lookup then
                    cm:kill_character(lookup,true,true)
                end
            end,0.2)
            cm:trigger_incident(charge.owner,"ulu_ruins",true)
        else
            -- Sacking can downgrade the buildings after CharacterSackedSettlement.
            -- Damage the surviving levels once the game has finished the downgrade.
            cm:callback(function()
                local town=cm:get_region(charge.key)
                if not town or town:is_null_interface() or town:is_abandoned() then return end
                each(town:slot_list(),function(slot)
                    if slot:has_building() then
                        local b=slot:building()
                        cm:instant_set_building_health_percent(charge.key,b:name(),math.max(0,b:percent_health()-50))
                    end
                end)
            end,0.2)
            harm(mf,25)
            incident(r,"powder")
        end
    end

    function sixth.listen()
        local function on(name,fn) core:add_listener("ulu_sixth_"..name,name,true,fn,true) end
        on("CharacterPerformsSettlementOccupationDecision",function(ctx)
            local k=ctx:occupation_decision_type()
            if k=="occupation_decision_raze" or k=="occupation_decision_raze_without_occupy" then blast(ctx,true)
            elseif k~="occupation_decision_sack" then state().powder=nil end
        end)
        on("CharacterSackedSettlement",function(ctx)
            if state().powder or current("cellars") then blast(ctx,false) end
        end)
        on("UnitTrained",function(ctx)
            local s,r=current("anvil")
            if not s then return end
            local u=ctx:unit()
            if not u:has_force_commander() or u:recruitment_source_key()~="province_recruitment" then return end
            local c=u:force_commander()
            if not c:has_region() or c:faction():name()~=s.owner or u:military_force():is_armed_citizenry()
                or c:region():province_name()~=r:province_name() then return end
            if s.trained_turn~=cm:turn_number() then s.trained,s.trained_turn={},cm:turn_number() end
            local id=tostring(u:command_queue_index())
            if s.trained[id] then return end
            s.trained[id]=true
            batch.upgrade(u,"ulu_anvil")
            if s.phase=="anvil" and s.count<10 then
                s.count=s.count+1
                if s.count==10 then offer(s,r,"anvil") end
            end
        end)
        on("ResearchCompleted",function(ctx)
            local s,r=current("riddle")
            if s and s.phase=="riddle" and not s.request and s.owner==ctx:faction():name() then
                offer(s,r,"riddle")
            end
        end)
        on("FactionTurnEnd",function(ctx)
            local s,r=current("door")
            if not s or s.phase~="door" or s.owner~=ctx:faction():name() or s.request then return end
            each(ctx:faction():character_list(),function(c)
                if not s.visitor and cm:char_is_agent(c) and not c:is_wounded() and c:has_region()
                    and c:region():name()==s.key and not c:is_embedded_in_military_force() then
                    s.visitor,s.request=c:command_queue_index(),"door"
                end
            end)
        end)
        on("CharacterTurnStart",function(ctx)
            local s,r=current("blackgrail")
            if not s or s.phase~="blackgrave" or r:public_order()<75 then return end
            local c=ctx:character()
            local trait="wh3_trait_blessing_of_the_lady"
            if c:has_region() and c:region():name()==s.key and c:faction():name()==s.owner
                and c:faction():subculture()~="wh_main_sc_brt_bretonnia" and not c:has_trait(trait)
                and cm:model():random_percent(c:in_settlement() and 20 or 5) then
                cm:force_add_trait(cm:char_lookup_str(c),trait,true,1)
            end
        end)
    end
end
