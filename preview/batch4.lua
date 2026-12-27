-- Regiments stay with the recipient after the site closes. The pool governs
-- availability and replenishment. The unit cap governs simultaneous armies.
do
    local function pool_unit(f,key)
        local found
        each(f:mercenary_pool():mercenary_pool_units(),function(u)
            if u:unit_record():key()==key then found=u end
        end)
        return found
    end
    local function capacity(f,rights)
        local b=cm:create_new_custom_effect_bundle("ulu_regiments")
        b:set_duration(0)
        for _,kind in ipairs(fourth.order) do
            local reward=rights[kind]
            if reward and reward.cap>0 then b:add_effect("ulu_right_"..kind,"faction_to_faction_own",reward.cap) end
        end
        cm:apply_custom_effect_bundle_to_faction(b,f)
    end
    function fourth.award(s)
        local data,key=state(),fourth.prizes[s.kind]
        data.rights=data.rights or {}
        data.rights[s.owner]=data.rights[s.owner] or {}
        local rights=data.rights[s.owner]
        local f=cm:get_faction(s.owner)
        local n=s.kind=="market" and 3 or 1
        local existing=pool_unit(f,key)
        if not rights[s.kind] then
            -- Regiments start at one. The tank has no hard unit
            -- cap and relies on its pool.
            local cap=n
            if not existing and s.kind~="tank" then cap=n-1 end
            rights[s.kind]={cap=cap,added=existing~=nil}
        end
        local reward=rights[s.kind]
        if reward.done then return end
        capacity(f,rights)
        if not existing then
            cm:add_unit_to_faction_mercenary_pool(f,key,"wh_dlc04_emp_units_of_renown_pool",
                n,100,n,0.1,"","","",true,key)
        elseif reward.added then
            cm:set_mercenary_pool_unit_scripted_capacity_bonus(existing,n,"ulu_"..s.kind)
            cm:add_units_to_faction_mercenary_pool(f:command_queue_index(),key,n)
        end
        reward.done=pool_unit(f,key)~=nil
    end

    function fourth.trained(ctx)
        local u=ctx:unit()
        if not u:has_force_commander() then return end
        local c=u:force_commander()
        if not c:has_region() then return end
        for _,pair in ipairs({{"nest","eyrie","ulu_eyrie"},{"ice","thaw","ulu_tusk"},{"range","waaagh","ulu_goblin"}}) do
            local s,r=batch.current(pair[1])
            if s and s.phase==pair[2] and s.owner==c:faction():name() and c:region():province_name()==r:province_name() then
                -- The purchasable set contains only the eligible unit keys.
                batch.upgrade(u,pair[3])
            end
        end
    end
end

do
    local current=batch.current
    local garrison="region_to_force_own_regionwide_if_garrison"
    local province="region_to_force_own_provincewide"
    local gauges={bell="chimes",prophet="congregation",nest="eggs",tank="guns",ice="cutters",
                  range="pilots",saint="pilgrims",field="roll",maw="places",market="ledger"}
    fourth.garrisons={prophet=true,nest=true,tank=true,ice=true,range=true,saint=true,field=true,maw=true,market=true}
    local function meter(k,n) return {"ulu_progress_"..k,"region_to_region_own",n} end

    local function bell(s,r,rows)
        local value=math.floor(corruption(r,"skaven"))
        local steps=value+10*math.min(12,s.count)
        local phase=steps==0 and "bell" or "bell"..steps
        if phase~=s.phase and not transform(s,phase) then return false end
        rows[1]=meter("tolls",s.count)
        rows[2]=meter("taint",value)
        rows[3]=meter("price",1300+50*steps)
        rows[4]=meter("receipts",13*value)
        rows[5]={"wh3_main_effect_winds_of_magic_pool_cap",province,13}
        return true
    end
    -- Use the same total as CA’s economy log. The tariff modifier alone
    -- would omit the value of the goods the faction exports.
    local function trade_share(f)
        return math.max(0,math.floor(f:trade_value()*0.1+0.5))
    end
    fourth.trade_share = trade_share
    function fourth.sync(s,r)
        local kind=s.kind
        if not gauges[kind] then return end
        local rows={}
        if kind=="bell" then
            if not bell(s,r,rows) then return end
        elseif kind=="prophet" and s.phase~="order" then
            local po=r:public_order()
            local phase=po<=-50 and "frenzy" or po<=-25 and "zeal" or "prophet"
            if phase~=s.phase then transform(s,phase) end
            if po<0 then rows[1]={"wh_main_effect_attribute_enable_unbreakable",garrison,1} end
        elseif kind=="nest" then
            rows[1]=meter("eggs",s.count)
        elseif kind=="tank" then
            rows[1]={"ulu_steam_charge",garrison,1}
            if s.phase=="blockhouse" then rows[2]={"wh_main_effect_character_stat_ammunition",garrison,50} end
        elseif kind=="ice" then
            rows[1]={"wh_dlc07_effect_attrition_immunity_snow",province,1}
            if s.phase=="ice" then rows[2]=meter("receipts",200) end
        elseif kind=="range" then
            local id=r:owning_faction():subculture()==third.grn and "greenskin" or "diver"
            rows[1]={"ulu_"..id.."_charge",province,1}
        elseif kind=="saint" then
            rows[1]=meter("receipts",200)
        elseif kind=="field" then
            rows[1]=meter("roll",s.count)
        elseif s.phase=="market" then
            rows[1]=meter("receipts",trade_share(r:owning_faction()))
        elseif kind=="maw" then
            rows[1]=meter("places",s.count)
            if s.fed then rows[2]={"ulu_maw_charge",province,1} end
            if not state().table_active then state().table_active=true refresh_province(r) end
        end
        if #rows>0 then region_effect(r,gauges[kind],0,rows)
        else cm:remove_effect_bundle_from_region("ulu_"..gauges[kind],s.key) end
    end

    function fourth.refresh(lord)
        if not state().table_active then return end
        local s,r=current("maw")
        local force=lord:military_force()
        local has=force:has_effect_bundle("ulu_proceeds")
        if s and s.owner==lord:faction():name() and lord:has_region() and lord:region():province_name()==r:province_name() then
            if not has then force_effect(lord,"proceeds",0,{{"wh_main_effect_force_all_campaign_post_battle_loot_mod",50,"force_to_general_own"}}) end
        elseif has then cm:remove_effect_bundle_from_force("ulu_proceeds",force:command_queue_index()) end
    end
    function fourth.remove(s)
        if gauges[s.kind] then cm:remove_effect_bundle_from_region("ulu_"..gauges[s.kind],s.key) end
        if s.kind=="prophet" and state().hunts then state().hunts.prophet=nil end
        if s.kind=="maw" then
            each(cm:get_faction(s.owner):character_list(),function(c)
                if cm:char_is_general_with_army(c) then fourth.refresh(c) end
            end)
            state().table_active=nil
        end
        for _,id in ipairs(s.blocked or {}) do
            local mf=cm:get_military_force_by_cqi(id)
            if mf and not mf:is_null_interface() and mf:has_effect_bundle("ulu_roadblock") then
                cm:remove_effect_bundle_from_force("ulu_roadblock",id)
            end
        end
    end

    function fourth.transfer_bell(s,r,host)
        local ids={}
        each(r:foreign_slot_managers(),function(manager)
            local f=manager:faction()
            if f:subculture()=="wh2_main_sc_skv_skaven" then ids[#ids+1]=f:command_queue_index() end
        end)
        local old=r:owning_faction()
        if not close(s) then return false end
        for _,id in ipairs(ids) do cm:remove_faction_foreign_slots_from_region(id,r:cqi()) end
        cm:trigger_incident_with_targets(old:command_queue_index(),"ulu_thirteen",0,0,0,0,r:cqi(),0)
        cm:transfer_region_to_faction(s.key,host:name())
        return true
    end

    local function tolls(s,r)
        if s.count==13 then fourth.deploy(s,r) return end
        local function change(n)
            cm:change_corruption_in_province_by(r:province_name(),"wh3_main_corruption_skaven",n,"events")
            return corruption(r,"skaven")
        end
        local value=corruption(r,"skaven")
        if value>0 then
            cm:treasury_mod(s.owner,13*math.floor(value))
            value=change(cm:random_number(3)==1 and -13 or 13)
        end
        if value<=0 then
            if close(s) then incident(r,"silence") end
            return
        end
        for i=1,3 do
            if s.count==12 and value<100 then break end
            if cm:model():random_percent(value) then
                s.count=s.count+1
                if s.count==13 then fourth.deploy(s,r) return end
                value=change(math.min(5,100-value))
                if s.count==10 then incident(r,"warning") end
            end
        end
        fourth.sync(s,r)
    end

    local function feast(s,r)
        local farm=false
        each(r:province():regions(),function(town)
            if not town:is_abandoned() and town:owning_faction():name()==s.owner and fourth.farm(town) then farm=true end
        end)
        local forces={}
        each(r:owning_faction():military_force_list(),function(mf)
            if mf:has_general() and not mf:is_armed_citizenry() then
                local c=mf:general_character()
                if c:has_region() and c:region():province_name()==r:province_name() then forces[#forces+1]=mf end
            end
        end)
        s.count=s.count+1+(farm and 1 or 0)+(#forces>0 and 1 or 0)
        if s.count>=3 and s.phase=="maw" then
            if not transform(s,"feast") then return end
            incident(r,"horn")
        end
        if s.count>=6 and not s.horn then
            fourth.award(s)
            s.horn=true
            incident(r,"snowhorn")
        end
        if s.count>=12 then
            s.count,s.fed=s.count-12,true
            for _,force in ipairs(forces) do
                each(force:unit_list(),function(unit)
                    local hp=unit:percentage_proportion_of_full_strength()
                    if hp>0 and hp<100 then cm:set_unit_hp_to_unary_of_maximum(unit,math.min(1,(hp+10)/100)) end
                end)
            end
            incident(r,"banquet")
        end
        fourth.sync(s,r)
    end

    local function recruit_necromancer(s)
        if s.wizard then return end
        local x,y=cm:find_valid_spawn_location_for_character_from_settlement(s.owner,s.key,false,true,9)
        if x and x>0 then
            local hero=cm:create_agent(s.owner,"wizard","wh_main_vmp_necromancer",x,y,true)
            if hero and not hero:is_null_interface() then s.wizard=true end
        end
    end
    local function muster(s,r)
        if s.phase=="barrow" then recruit_necromancer(s) return end
        if s.count<4 then
            if transform(s,"field"..(s.count+1)) then s.count=s.count+1 end
        elseif r:owning_faction():subculture()=="wh_main_sc_vmp_vampire_counts" then
            if not transform(s,"barrow") then return end
            fourth.award(s)
            recruit_necromancer(s)
            incident(r,"burial")
        else
            fourth.deploy(s,r)
            return
        end
        fourth.sync(s,r)
    end
    local function prophecy(s,r)
        if s.phase=="order" then return end
        fourth.sync(s,r)
        if s.must_spawn then fourth.deploy(s,r)
        elseif not s.deployed and not s.request and r:public_order()>=100 and cm:get_total_corruption_value_in_region(r)==0 then
            offer(s,r,"doom")
        end
    end
    function fourth.tick(s,r)
        if s.kind=="bell" then tolls(s,r)
        elseif s.kind=="prophet" then prophecy(s,r)
        elseif s.kind=="field" then muster(s,r)
        elseif s.kind=="maw" then feast(s,r)
        elseif s.kind=="nest" and s.hatches then fourth.hatch(s,r,0)
        elseif s.phase=="ice" and s.cracked then fourth.thaw(s,r) end
    end
    function fourth.thaw(s,r)
        s.cracked=true
        if not transform(s,"thaw") then return end
        s.cracked=nil
        if r:owning_faction():subculture()=="wh_dlc08_sc_nor_norsca" then fourth.award(s) end
        fourth.sync(s,r)
        incident(r,"thawed")
    end
    function fourth.hatch(s,r,amount)
        if s.count==3 then return end
        s.hatches=math.min(3,(s.hatches or s.count)+amount)
        while s.count<s.hatches do
            if s.count<2 and not transform(s,s.count==0 and "chick" or "pair") then return end
            s.count=s.count+1
        end
        s.hatches=nil
        fourth.sync(s,r)
        if s.count==3 then offer(s,r,"hatch") end
    end
    local function faith()
        local s,r=current("saint")
        if s and not fourth.faith(r) then close(s) end
    end
    function fourth.begin(f,turn)
        if f:is_human() then
            faith()
            local rights=state().rights
            for kind,reward in pairs(rights and rights[f:name()] or {}) do
                if not reward.done then fourth.award({owner=f:name(),kind=kind}) end
            end
            for _,h in pairs(state().history or {}) do
                for key,t in pairs(h) do if t+recent<turn then h[key]=nil end end
            end
            local market,port=current("market")
            if market and market.phase=="market" and market.owner==f:name() and market.started<turn then
                cm:treasury_mod(market.owner,trade_share(f))
                fourth.sync(market,port)
            end
            for _,kind in ipairs({"saint","ice"}) do
                local s=current(kind)
                if s and s.owner==f:name() and s.started<turn and (kind=="saint" or s.phase=="ice") then
                    cm:treasury_mod(s.owner,200)
                end
            end
        end
        local s,r=current("tank")
        if s and f:at_war_with(r:owning_faction()) then
            each(r:characters_in_region(),function(c)
                if cm:char_is_general_with_army(c) and c:faction():name()==f:name() then
                    force_effect(c,"roadblock",1,{{"wh_main_effect_force_all_campaign_movement_range",-40}})
                    s.blocked=s.blocked or {}
                    s.blocked[#s.blocked+1]=c:military_force():command_queue_index()
                end
            end)
        end
        if f.subculture and f:subculture()==fourth.ogres then
            s=current("maw")
            if s then
                each(f:military_force_list(),function(mf)
                    if mf:has_general() and not mf:is_armed_citizenry() then
                        local c=mf:general_character()
                        if c:has_region() and c:region():name()==s.key then
                            local meat=mf:pooled_resource_manager():resource("wh3_main_ogr_meat")
                            if not meat:is_null_interface() then cm:pooled_resource_factor_transaction(meat,"events",15) end
                        end
                    end
                end)
            end
        end
    end

    local function lord_at(s,c)
        return c and not c:is_null_interface() and cm:char_is_general_with_army(c)
            and c:faction():name()==s.owner and c:has_region() and c:region():name()==s.key
    end
    local function noble(s)
        if not s.lord then return end
        local c=cm:get_character_by_cqi(s.lord)
        if c and not c:is_null_interface() and c:faction():name()==s.owner and cm:char_is_general_with_army(c) then return c end
    end
    local function no_slavers()
        local all=cm:model():world():faction_list()
        for i=0,all:num_items()-1 do
            local f=all:item_at(i)
            if not f:is_dead() and fourth.slavers[f:subculture()] then return false end
        end
        return true
    end
    fourth.no_slavers = no_slavers
    function fourth.finish(f)
        local s,r=current("range")
        if s then
            batch.attrition(s,r,f,false,s.phase=="waaagh" and 4 or 2)
        end
        if f:subculture()==fourth.ogres then
            each(f:military_force_list(),function(mf)
                if mf:has_general() and not mf:is_armed_citizenry() then
                    local c=mf:general_character()
                    if c:has_region() then fourth.record("ogres",c:region()) end
                end
            end)
        end
        if not f:is_human() then return end
        for _,kind in ipairs({"tank","range","market"}) do
            local site,home=current(kind)
            if site and site.owner==f:name() and site.phase==kind and not site.request then
                local candidate
                each(home:characters_in_region(),function(c)
                    if not lord_at(site,c) then return end
                    local team,art=0,false
                    if kind~="market" then
                        each(c:military_force():unit_list(),function(u)
                            if u:is_unit_in_set("all_land_artillery") then art=true end
                            if u:is_unit_in_set("cavalry_units") or u:is_unit_in_set("chariots")
                                or u:unit_category()=="cavalry" or u:unit_category()=="chariot" then team=team+1 end
                        end)
                    end
                    if kind=="tank" and team>=2 or kind=="range" and c:in_settlement() and art
                        or kind=="market" and (site.found or no_slavers()) then
                        local id=c:command_queue_index()
                        if not candidate or id<candidate then candidate=id end
                    end
                end)
                if candidate then
                    if kind=="market" then site.lord,site.found=candidate,true end
                    site.request=kind=="market" and "pages" or kind=="tank" and "horses" or "artillery"
                end
            end
        end
    end
    function fourth.arrive(c,r)
        local s=state().sites[r:name()]
        if not s or s.phase~="saint" or s.request or not active(s) then return end
        if not c:faction():is_human() and imperial[c:faction():subculture()] and cm:char_is_general_with_army(c)
            and fourth.faith(r) then offer(s,r,"patron") end
    end

    local dedications={"sigmar","lady","ulric","ursun"}
    fourth.choices={doom=true,hatch=true,horses=true,artillery=true,patron=true,pages=true}
    function fourth.choose(s,r,event,choice)
        if choice<0 or choice>(event=="patron" and 3 or 1) then return false end
        local first=choice==0
        if event=="doom" then
            if first then return close(s) end
            s.must_spawn=true
            fourth.deploy(s,r)
            return true
        elseif event=="patron" then
            if not fourth.faith(r) then return close(s) end
            if not transform(s,dedications[choice+1]) then return false end
        elseif event=="hatch" then
            if not transform(s,first and "eyrie" or "roosted") then return false end
            if not first then fourth.award(s) end
        elseif event=="horses" then
            if first then
                if not close(s) then return false end
                local prior = (state().rights or {})[s.owner]
                if not (prior and prior.tank) then fourth.award({owner=s.owner,kind="tram"}) end
                return true
            elseif not transform(s,"blockhouse") then return false end
        elseif event=="artillery" then
            if first then return close(s) end
            if not transform(s,"waaagh") then return false end
        elseif event=="pages" then
            if first then
                if not transform(s,"quarter") then return false end
                fourth.sync(s,r)
                return true
            end
            local c=noble(s)
            if not c then s.lord=nil return true end
            if not close(s) then return false end
            fourth.award(s)
            cm:force_add_trait(cm:char_lookup_str(c),"ulu_convoy",true,1)
            state().runner={owner=s.owner,id=s.lord}
            return true
        end
        fourth.sync(s,r)
        return true
    end

    function fourth.victory(kind,hunt,cqi)
        if kind=="prophet" then
            local s,r=current(kind)
            if not s or s.key~=hunt.region or s.owner~=hunt.owner then return true end
            if not cqi then return close(s) end
            if not transform(s,"order") then return false end
            s.invader=nil
            fourth.sync(s,r)
            incident(r,"shrine")
        elseif cqi then
            local r=cm:get_region(hunt.region)
            cm:change_corruption_in_province_by(r:province_name(),"wh3_main_corruption_vampiric",-60,"events")
            local c=cm:get_character_by_cqi(cqi)
            if c and not c:is_null_interface() and c:faction():name()==hunt.owner then
                cm:force_add_trait(cm:char_lookup_str(c),"ulu_pyre",true,1)
            end
            if not r:is_abandoned() and r:owning_faction():name()==hunt.owner then incident(r,"pyre") end
        end
        return true
    end
    local function convoy(winners,targets,turn)
        local d=state()
        local runner=d.runner
        if runner and runner.last~=turn and winners[runner.owner]==runner.id then
            local c=cm:get_character_by_cqi(runner.id)
            if c and not c:is_null_interface() and c:faction():is_factions_turn() and c:has_trait("ulu_convoy") then
                runner.last=turn
                cm:replenish_action_points(cm:char_lookup_str(c),math.min(1,(c:action_points_remaining_percent()+30)/100))
            end
        end
        local s,r=current("market")
        if not s or s.phase~="market" or s.found or not winners[s.owner] then return end
        for _,name in pairs(targets) do
            local loser=cm:get_faction(name)
            if loser and fourth.slavers[loser:subculture()] then
                s.found,s.lord=true,winners[s.owner]
                if noble(s) then offer(s,r,"pages") end
                return
            end
        end
    end
    function fourth.sea_battle(pb,turn)
        if not (pb:attacker_won() or pb:defender_won()) then return end
        local winners,targets={},{}
        for _,side in ipairs({"attacker","defender"}) do
            local victory=(side=="attacker")==pb:attacker_won()
            for i=1,cm["pending_battle_cache_num_"..side.."s"](cm) do
                local id,force,name=cm["pending_battle_cache_get_"..side](cm,i)
                if victory then winners[name]=winners[name] or id
                elseif force then targets[force]=name end
            end
        end
        convoy(winners,targets,turn)
        fifth.battle(pb,nil,winners,targets)
    end
    local function neighbours(a,b)
        if a:province_name()==b:province_name() then return true end
        local adjacent=false
        each(a:province():regions(),function(town)
            each(town:adjacent_region_list(),function(other)
                if other:province_name()==b:province_name() then adjacent=true end
            end)
        end)
        return adjacent
    end
    local function history(pb,r)
        local n,art=0,false
        local strength={attacker=0,defender=0}
        for _,side in ipairs({"attacker","defender"}) do
            local roster=cm["pending_battle_cache_get_"..side.."_units"]
            if roster then
                for i=1,cm["pending_battle_cache_num_"..side.."s"](cm) do
                    local _,_,name=cm["pending_battle_cache_get_"..side](cm,i)
                    local f=cm:get_faction(name)
                    local empire=f and f.subculture and f:subculture()=="wh_main_sc_emp_empire"
                    for _,row in ipairs(roster(cm,i) or {}) do
                        local k=row.unit_key
                        n=n+1
                        strength[side]=strength[side]+(fourth.models[k] or 1)
                        if empire and k:match("_veh_steam_tank") then fourth.record("steam",r) end
                        if fourth.artillery[k] then art=true end
                    end
                end
            end
        end
        if n>=30 then
            -- The two kill fractions have different denominators. Reconstruct
            -- starting headcounts from actual casualties wherever available.
            local a,b=pb:percentage_of_attacker_killed(),pb:percentage_of_defender_killed()
            local wa,wb=strength.attacker,strength.defender
            if a>0 and b>0 then wa,wb=pb:attacker_casulaties()/a,pb:defender_casulaties()/b end
            if wa+wb>0 and wa*a+wb*b+0.0001>=(wa+wb)*0.5 then fourth.record("dead",r) end
        end
        return art
    end
    function fourth.battle(pb,r,turn,winners,targets)
        local art=history(pb,r)
        convoy(winners,targets,turn)
        local s,home=current("nest")
        if s and s.count<3 and winners[s.owner] and neighbours(home,r) then fourth.hatch(s,home,1) end
        s=current("ice")
        if s and s.key==r:name() and s.phase=="ice" and art then fourth.thaw(s,r) end
        s=current("prophet")
        if s and s.phase~="order" and s.key==r:name() and winners[s.owner] and pb:defender_won()
            and cm:pending_battle_cache_faction_is_defender(s.owner) and pb:has_contested_garrison() then
            cm:set_public_order_of_province_for_region(s.key,math.min(100,r:public_order()+25))
            prophecy(s,r)
        end
    end
    -- Losing the settlement can remove its foreign slot before ownership
    -- changes. Keep the target on the raid until CA has settled the battle.
    local function doom_raid(host)
        local raids=state().raids
        local job=raids and raids[host]
        if job and job.doom then return job end
    end
    local function resolve_invasion(job)
        if doom_raid(job.host)~=job then return end
        local r=cm:get_region(job.target)
        if not r:is_abandoned() and r:owning_faction():name()==job.host then
            cm:set_region_abandoned(job.target)
        end
        local s=current("prophet")
        if s and s.invader==job.host and s.key==job.target and not r:is_abandoned()
            and r:owning_faction():name()==job.enemy then return end
        state().raids[job.host]=nil
        local c=cm:get_character_by_cqi(job.leader)
        if c and not c:is_null_interface() and c:faction():name()==job.host then
            cm:cai_enable_movement_for_character(cm:char_lookup_str(c))
        end
    end
    local function invade(context)
        local host=context:faction()
        local job=doom_raid(host:name())
        if not job or job.ordered==cm:turn_number() then return end
        local s,r=current("prophet")
        if not s or s.key~=job.target or s.invader~=host:name() then resolve_invasion(job) return end
        local army=cm:get_military_force_by_cqi(job.force)
        if not army or army:is_null_interface() or not army:has_general() then return end
        local lord=army:general_character()
        if lord:faction():name()~=host:name() or not host:at_war_with(r:owning_faction()) then return end
        job.ordered,job.leader=cm:turn_number(),lord:command_queue_index()
        local lookup=cm:char_lookup_str(lord)
        cm:cai_disable_movement_for_character(lookup)
        cm:enable_movement_for_character(lookup)
        cm:replenish_action_points(lookup)
        cm:attack_region(lookup,job.target)
    end
    function fourth.transfer(c,r)
        local job=not r:is_abandoned() and doom_raid(r:owning_faction():name())
        if job and job.target==r:name() then cm:callback(function() resolve_invasion(job) end,0.2) end
        if not c.previous_faction then return end
        local prev=c:previous_faction()
        local h=state().history
        if h and h.slavers then h.slavers[r:name()]=nil end
        if prev and not prev:is_null_interface() and fourth.slavers[prev:subculture()] and not r:is_abandoned()
            and c:reason()~="diplomacy trade" then fourth.record("slavers",r) end
    end
    function fourth.listen(listen)
        listen("FactionBeginTurnPhaseNormal",true,invade)
        core:add_listener("ulu_doom_aftermath","FactionTurnEnd",true,function(c)
            local job=doom_raid(c:faction():name())
            if job then resolve_invasion(job) end
        end,true)
        listen("UnitTrained",true,fourth.trained)
        listen("CharacterSackedSettlement",true,function(c) fourth.record("sack",c:garrison_residence():region()) end)
        listen("BuildingDemolished",true,function() cm:callback(faith,0.1) end)
        listen("EndOfRound",true,function()
            local s,r=current("range")
            if not s or not s.exposed then return end
            each(cm:model():world():faction_list(),function(f)
                if not f:is_dead() then batch.attrition(s,r,f,true,s.phase=="waaagh" and 4 or 2) end
            end)
            s.exposed=nil
        end)
        listen("PooledResourceChanged",function(c)
            return c:resource():key()=="wh3_main_corruption_skaven" and current("bell")~=nil
        end,function()
            cm:callback(function()
                local s,r=current("bell")
                if not s or s.count==13 then return end
                if corruption(r,"skaven")<=0 then
                    if close(s) then incident(r,"silence") end
                else fourth.sync(s,r) end
            end,0.1)
        end)
    end
end
