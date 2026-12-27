-- All IDs stored here survive a save. Keep live interfaces inside one event.
do
    local current=batch.current
    local province="region_to_force_own_provincewide"
    local region="region_to_region_own"
    local types={"skaven","vampiric","chaos","khorne","slaanesh","nurgle","tzeentch"}
    local gauges={cauldron="brew",residence="cases",pit="race",burrow="passage",
                  refugees="charter",warshrine="favours"}
    local function meter(key,n) return {"ulu_progress_"..key,region,n} end
    local function change(r,k,n)
        cm:change_corruption_in_province_by(r:province_name(),"wh3_main_corruption_"..k,n,"events")
    end
    local function dominant(r,draw)
        local max,keys=-1,{}
        for _,k in ipairs(types) do
            local n=corruption(r,k)
            if n>max then keys,max={},n end
            if n==max then keys[#keys+1]=k end
        end
        if max==0 and not draw then return end
        return keys[draw and #keys>1 and cm:random_number(#keys) or 1]
    end
    local function character(s)
        local c=s.lord and cm:get_character_by_cqi(s.lord)
        if c and not c:is_null_interface() and c:faction():name()==s.owner and not c:is_wounded() then return c end
    end
    local function bless(c,key)
        if not c:has_trait(key) then cm:force_add_trait(cm:char_lookup_str(c),key,true,1) end
    end
    local function foreign(m,pattern)
        return m:slot_set_key():match(pattern)~=nil
    end
    local function wound(s,r,chapter)
        local candidates={}
        local owner=r:owning_faction()
        each(chapter and r:province():regions() or owner:region_list(),function(place)
            each(place:characters_in_region(),function(c)
                if cm:char_is_agent(c) and not c:is_wounded() and owner:at_war_with(c:faction())
                    and (not chapter or not c:is_embedded_in_military_force()) then
                    candidates[#candidates+1]={hero=c,id=c:command_queue_index(),d=fifth.distance(c,r:settlement())}
                end
            end)
        end)
        table.sort(candidates,function(a,b) return a.d<b.d or a.d==b.d and a.id<b.id end)
        for i=1,math.min(#candidates,chapter and 1 or 3) do
            cm:wound_character(cm:char_lookup_str(candidates[i].hero),5)
        end
    end
    local function recruit_hunter(s)
        if s.hunter then return end
        local x,y=cm:find_valid_spawn_location_for_character_from_settlement(s.owner,s.key,false,true,9)
        if x and x>0 then
            local h=cm:create_agent(s.owner,"spy","wh_main_emp_witch_hunter",x,y,true)
            if h and not h:is_null_interface() then s.hunter=true end
        end
    end
    local function tier(r)
        local slot=r:settlement():primary_slot()
        return slot:has_building() and slot:building():building_level() or 0
    end
    local function ready(s,r)
        if s.request or s.phase~="refugees" then return end
        local n=tier(r)
        if n>s.tier or n>=(r:is_province_capital() and 5 or 3) or s.resettled then
            offer(s,r,"refugees_"..s.origin)
        end
    end
    local function chapel(s,r)
        if s.phase~="pilgrims" then return end
        s.consecrate=true
        if transform(s,"chapel") then s.consecrate=nil incident(r,"splinter") end
    end

    -- Copy the candidates on each attempt. CA caches the original list for all
    -- returning factions of that culture, including a second try after failure.
    function fifth.weighted(candidates,home)
        local list,target={}
        for i,p in ipairs(candidates) do
            list[i]=p
            if p:key()==home then target=p end
        end
        if target then list[#list+1]=target list[#list+1]=target end
        return list
    end
    function fifth.install()
        if not cm.get_region or not getfenv then return end
        local env=getfenv(cm.get_region)
        local key="attempt_to_spawn_scripted_army_for_region_owning_daemon_faction"
        local original=env[key]
        if type(original)~="function" or original==fifth.handler then return end
        fifth.handler=function(f,name,sc,data,candidates)
            if sc==fifth.nurgle then
                local s,r=current("cauldron")
                if s and s.phase~="hospital" then candidates=fifth.weighted(candidates,r:province_name()) end
            end
            return original(f,name,sc,data,candidates)
        end
        env[key]=fifth.handler
    end

    -- A plague spawned directly by a campaign script bypasses the spread roll.
    -- Remove only negative symptoms defined by the game. Leave its internal
    -- infection clock, positive symptoms and unrelated effects alone.
    local function treat(target,army)
        if not target.get_plague_if_infected or target:get_plague_if_infected():is_null_interface() then return end
        local keys={}
        each(target:effect_bundles(),function(b)
            if fifth.symptoms[b:key()] then keys[#keys+1]=b:key() end
        end)
        for _,key in ipairs(keys) do
            if army then cm:remove_effect_bundle_from_force(key,target:command_queue_index())
            else cm:remove_effect_bundle_from_region(key,target:name()) end
        end
    end
    function fifth.arrive(c,r)
        local s,home=current("cauldron")
        if s and r:province_name()==home:province_name() and c:faction():name()==s.owner
            and cm:char_is_general_with_army(c) then treat(c:military_force(),true) end
    end
    local function protect(s,r)
        each(r:province():regions(),function(other)
            if s.phase=="hospital" and not other:is_abandoned() and other:owning_faction():name()==s.owner then
                treat(other,false)
            end
            each(other:characters_in_region(),function(c)
                if c:faction():name()==s.owner and cm:char_is_general_with_army(c) then
                    treat(c:military_force(),true)
                end
            end)
        end)
    end
    local function infected()
        local site=current("cauldron")
        if not site or site.treating then return end
        site.treating=true
        cm:callback(function()
            site.treating=nil
            local r=active(site)
            if r then protect(site,r) end
        end,0.2)
    end
    local function quarantine(s,r)
        local applied={}
        each(r:province():regions(),function(other)
            if not other:is_abandoned() and other:owning_faction():name()==s.owner then
                region_effect(other,"quarantine",0,{{"wh2_main_effect_plague_infectivity_mod",region,-100}})
                applied[other:name()]=true
            end
        end)
        for name in pairs(s.locals or {}) do
            if not applied[name] then cm:remove_effect_bundle_from_region("ulu_quarantine",name) end
        end
        s.locals=applied
    end
    function fifth.refresh(c)
        if not state().watching then return end
        local _,home=current("residence")
        local mf=c:military_force()
        local has=mf:has_effect_bundle("ulu_watched")
        if home and c:has_region() and c:region():province_name()==home:province_name() then
            if not has then force_effect(c,"watched",0,{{stealth,-1,lord_scope}}) end
        elseif has then cm:remove_effect_bundle_from_force("ulu_watched",mf:command_queue_index()) end
    end
    local function disease(rows,scope)
        rows[#rows+1]={"wh2_main_effect_force_all_campaign_enable_disease_attrition",scope,1}
        rows[#rows+1]={"ulu_virulence",scope,25}
    end
    local charters={
        brt={{"ulu_horse_pay",province,-30}},
        ksl={{"wh_dlc07_effect_attrition_immunity_snow",province,1},
             {"wh_main_effect_force_all_campaign_replenishment_rate",province,15}},
        hef={{"wh3_main_effect_winds_of_magic_pool_cap",province,30}},
        lzd={{"wh3_main_effect_force_army_campaign_attrition_mountain_swamp_immunity",province,1}}
    }
    function fifth.sync(s,r)
        local name=gauges[s.kind]
        if not name then return end
        local rows={}
        if s.kind=="pit" then
            rows={meter("champion",s.count)}
            if s.count==2 then rows[2]=meter("due",1) end
        elseif s.kind=="warshrine" then
            if s.phase=="warshrine" then rows[1]=meter("favour",s.count) end
            disease(rows,"region_to_force_enemy")
        elseif s.kind=="cauldron" then
            s.treating=nil
            protect(s,r)
            -- Infection resistance concerns transmission. The second effect
            -- also blocks disease damage if another script forces a plague.
            rows={{"wh2_main_effect_plague_infectivity_mod",province,-100},
                  {"wh2_dlc16_effect_attrition_immunity_plague",province,1}}
            if s.phase=="hospital" then
                quarantine(s,r)
            else
                rows[#rows+1]=meter("return",3)
                if r:owning_faction():subculture()~=fifth.nurgle then
                    rows[#rows+1]={"wh_main_effect_province_growth_building","region_to_province_own",-40}
                end
                if s.phase=="strain" then disease(rows,"region_to_force_enemy_provincewide") end
            end
        elseif s.kind=="burrow" then
            rows={{"wh_main_effect_force_all_campaign_movement_range","region_to_force_own",40},
                  {"wh_main_effect_force_army_campaign_ambush_defence_success_chance","region_to_force_own",-40}}
        elseif s.kind=="residence" then
            local chapter=s.phase=="chapter"
            rows={{("wh3_main_effect_corruption_%s_buildings"):format(s.taint)..(chapter and "" or "_bad"),region,chapter and -8 or 5}}
            rows[2]={"wh_main_effect_agent_action_success_chance_enemy_building","ulu_dragnet",-30}
            state().watching=true
            refresh_province(r)
        elseif s.kind=="refugees" and s.phase~="refugees" then
            rows=charters[s.origin] or {}
        end
        if #rows>0 then region_effect(r,name,0,rows) end
    end
    function fifth.remove(s)
        local name=gauges[s.kind]
        if not name then return end
        cm:remove_effect_bundle_from_region("ulu_"..name,s.key)
        for key in pairs(s.locals or {}) do
            cm:remove_effect_bundle_from_region("ulu_quarantine",key)
        end
        if s.kind=="residence" then
            refresh_province(cm:get_region(s.key))
            state().watching=nil
        end
    end

    -- A collapse is credited to the Burrow even if the destroyed or exposed
    -- Under-City is at the other end of the empire.
    local function breach(s,r)
        if active(s) and (s.must_spawn or corruption(r,"skaven")>=100) then
            s.must_spawn=true
            fourth.deploy(s,r)
        end
    end
    function fifth.collapse(s,r)
        if s.must_spawn then return end
        local best,dist,idx
        local owner=r:owning_faction()
        each(owner:region_list(),function(other)
            each(other:foreign_slot_managers(),function(m)
                if foreign(m,"slot_set_underempire") and not m:has_been_discovered(owner:command_queue_index()) then
                    local d=fifth.distance(other:settlement(),r:settlement())
                    if not dist or d<dist or d==dist and other:cqi()<idx then
                        best,dist,idx=m,d,other:cqi()
                    end
                end
            end)
        end)
        if best then cm:foreign_slot_set_reveal_to_faction(owner,best) end
        change(r,"skaven",30)
        breach(s,r)
    end
    function fifth.victory(hunt,cqi)
        local c=cqi and cm:get_character_by_cqi(cqi)
        if not c or c:is_null_interface() or c:faction():name()~=hunt.owner then return end
        bless(c,"ulu_tunnel")
        local r=cm:get_region(hunt.region)
        if not r:is_abandoned() and r:owning_faction():name()==hunt.owner then incident(r,"tunnels") end
    end
    local function ladle(s,r)
        if s.phase=="cauldron" and not s.request and corruption(r,"nurgle")>=50 then offer(s,r,"ladle") end
    end
    function fifth.start(s,r)
        if s.kind=="residence" then s.taint=dominant(r,true)
        elseif s.kind=="refugees" then
            s.tier,s.ruins=tier(r),fifth.ruins(r)
            s.origin=fifth.people[s.ruins[1] and s.ruins[1].race] or fifth.people[r:owning_faction():subculture()]
        end
        fifth.sync(s,r)
        -- CA finalises its saved region and queues the discovery message after
        -- creation_event. Delay immediate decisions and the possible breach.
        if s.kind=="refugees" or s.kind=="cauldron" or s.kind=="burrow" then
            s.initial=true
            cm:callback(function()
                local home=active(s)
                if home then fifth.initial(s,home) end
            end,0.2)
        end
    end
    function fifth.initial(s,r)
        if not s.initial then return end
        s.initial=nil
        if s.kind=="refugees" then ready(s,r)
        elseif s.kind=="cauldron" then ladle(s,r)
        elseif s.kind=="burrow" then fifth.collapse(s,r) end
    end
    function fifth.tick(s,r,turn)
        if s.initial then fifth.initial(s,r) if not active(s) then return end end
        if s.kind=="pilgrims" then
            cm:treasury_mod(s.owner,-100)
            if s.consecrate then chapel(s,r) end
            if s.phase=="chapel" and r:owning_faction():subculture()=="wh_main_sc_brt_bretonnia" then
                cm:faction_add_pooled_resource(s.owner,"brt_chivalry","buildings",2)
            end
        elseif s.kind=="cauldron" then
            protect(s,r)
            if s.phase~="hospital" and r:owning_faction():subculture()==fifth.nurgle then
                cm:faction_add_pooled_resource(s.owner,"wh3_main_nur_infections","events",s.phase=="strain" and 200 or 100)
            end
            ladle(s,r)
        elseif s.phase=="chapter" then
            recruit_hunter(s)
            wound(s,r,true)
        elseif s.kind=="burrow" then breach(s,r)
        elseif s.phase=="refugees" then
            cm:treasury_mod(s.owner,-150)
            ready(s,r)
        end
        if s.request and (s.request=="names" or s.request=="voice") and not character(s) then
            s.request,s.lord,s.pending=nil,nil,nil
        end
    end

    fifth.choices={ladle=true,names=true,voice=true}
    function fifth.refugee_choice(event) return event:match("^refugees_") end
    function fifth.choose(s,r,event,choice)
        if choice~=0 and choice~=1 then return false end
        local first=choice==0
        if event=="ladle" and s.phase=="cauldron" then
            if not transform(s,first and "hospital" or "strain") then return false end
            if first then change(r,"nurgle",-50) end
        elseif event=="names" and s.phase=="residence" then
            local c=character(s)
            if not c then s.lord=nil return true end
            if first then
                if not transform(s,"chapter") then return false end
                change(r,s.taint,-50)
                recruit_hunter(s)
            else
                if not close(s) then return false end
                bless(c,"ulu_inquisitor")
                wound(s,r,false)
                return true
            end
        elseif s.phase=="refugees" and event=="refugees_"..s.origin then
            if first then
                if not close(s) then return false end
                local extra=math.min(2,5-r:development_points())
                if extra>0 then cm:add_development_points_to_region(s.key,extra) end
                fourth.award({owner=s.owner,kind="company_"..s.origin})
                return true
            end
            if not transform(s,"charter_"..s.origin) then return false end
        elseif event=="voice" and s.phase=="warshrine" then
            local c=character(s)
            if not c then s.lord=nil return true end
            if first then
                if not close(s) then return false end
                change(r,"chaos",-50)
                bless(c,"ulu_shattered")
                return true
            end
            if not transform(s,"consecrated") then return false end
            bless(c,"ulu_answered")
        else return false end
        fifth.sync(s,r)
        return true
    end

    local pilgrims={wh_main_brt_louen_leoncouer=true,wh_dlc07_brt_fay_enchantress=true,
                    wh2_dlc14_brt_repanse=true,wh_dlc07_brt_green_knight=true}
    local function relic(c)
        if not c:has_region() then return end
        local r=c:region()
        local knights=false
        if cm:char_is_general_with_army(c) then
            each(c:military_force():unit_list(),function(u)
                if u.unit_key and u:unit_key()=="wh_main_brt_cav_grail_knights" then knights=true end
            end)
        end
        if knights or c.character_subtype_key and pilgrims[c:character_subtype_key()] then fourth.record("relic",r) end
        local s=current("pilgrims")
        if knights and s and s.key==r:name() and s.started<cm:turn_number() then chapel(s,r) end
    end
    local function visitor(f,s,r,hero)
        if not s or s.owner~=f:name() or s.phase~=s.kind or s.request or not hero and s.count<3 then return end
        local candidate
        each(r:characters_in_region(),function(c)
            if c:faction():name()~=s.owner or not c:has_region() or c:region():name()~=s.key then return end
            if hero and cm:char_is_agent(c) and not c:is_embedded_in_military_force() and not c:is_wounded()
                or not hero and cm:char_is_general_with_army(c) then
                if not candidate or c:command_queue_index()<candidate:command_queue_index() then candidate=c end
            end
        end)
        if not candidate then return end
        s.lord=candidate:command_queue_index()
        if hero and not s.paid then
            cm:add_agent_experience(cm:char_lookup_str(candidate),4000,false)
            s.paid=true
        end
        s.request=hero and "names" or "voice"
    end
    function fifth.finish(f)
        local shrine,altar=current("warshrine")
        if shrine then fifth.count(shrine,altar) end
        if f:subculture()=="wh_main_sc_brt_bretonnia" then
            each(f:character_list(),relic)
        elseif f.military_force_list then
            each(f:military_force_list(),function(mf)
                if mf:has_general() and not mf:is_armed_citizenry() then relic(mf:general_character()) end
            end)
        end
        if f:is_human() then
            local s,r=current("residence")
            visitor(f,s,r,true)
            s,r=current("warshrine")
            visitor(f,s,r,false)
        end
    end

    local function in_province(kind,c)
        local s,r=current(kind)
        if s and s.owner==c:faction():name() and r:province_name()==c:region():province_name() then return s,r end
    end
    function fifth.recruit(c)
        if not current("refugees") or not c:has_region() then return end
        local s=in_province("refugees",c)
        if s and s.phase=="charter_hef" and c:is_caster() then
            s.casters=s.casters or {}
            local id=tostring(c:command_queue_index())
            if not s.casters[id] then
                s.casters[id]=true
                cm:add_agent_experience(cm:char_lookup_str(c),5,true)
            end
        end
    end
    function fifth.trained(ctx)
        if not current("pit") and not current("pilgrims") and not current("refugees") then return end
        local u=ctx:unit()
        if not u:has_force_commander() then return end
        local c=u:force_commander()
        if not c:has_region() or u:military_force():is_armed_citizenry() then return end
        local p=in_province("pilgrims",c)
        if p and p.phase=="chapel" then batch.upgrade(u,"ulu_lance") end
        local h=in_province("refugees",c)
        if h and h.phase=="charter_def" then batch.upgrade(u,"ulu_venom")
        elseif h and h.phase=="charter_wef" then batch.upgrade(u,"ulu_path") end
        local s,r=in_province("pit",c)
        if not s or u:recruitment_source_key()~="province_recruitment" or u:unit_caste()~="melee_infantry" then return end
        local id=tostring(u:command_queue_index())
        if s.recruit_turn~=cm:turn_number() then s.recruit_turn,s.trained=cm:turn_number(),{} end
        if s.trained[id] then return end
        s.trained[id]=true
        s.count=(s.count+1)%3
        local ranks=math.min(s.count==0 and 5 or 2,9-u:experience_level())
        if ranks>0 then cm:add_experience_to_unit(u,ranks) end
        if s.count==0 then
            batch.upgrade(u,"ulu_champion")
            if not s.winner then
                s.winner=true
                fourth.award(s)
                incident(r,"champion")
            end
        end
        fifth.sync(s,r)
    end

    -- Under-City removals can be reported twice during a region transfer.
    local function collapsed(ctx)
        local r=ctx:region()
        local reason=ctx:reason()
        if not ctx:slot_set_key():match("slot_set_underempire") or reason=="transfer_failed"
            or reason=="region_transfer" or reason=="allied_slots_added" then return end
        local data=state()
        data.seals=data.seals or {}
        local id=r:name().."/"..ctx:owner():name()
        if data.seals[id]==cm:turn_number() then return end
        data.seals[id]=cm:turn_number()
        fourth.record("collapse",r)
        local s,home=current("burrow")
        if s and not r:is_abandoned() and r:owning_faction():name()==s.owner then fifth.collapse(s,home) end
    end
    -- A voluntary abandonment and a razing both change ownership. Only
    -- the battle decision supplies the former ruler and the reason together.
    local function occupation(ctx)
        local kind=ctx:occupation_decision_type()
        local razed=kind=="occupation_decision_raze" or kind=="occupation_decision_raze_without_occupy"
        if not razed and kind~="occupation_decision_occupy" and kind~="occupation_decision_loot"
            and kind~="occupation_decision_occupy_and_vassal" then return end
        local r=ctx:garrison_residence():region()
        local name=ctx:previous_owner()
        local old=name and name~="" and cm:get_faction(name)
        local race=old and not old:is_null_interface() and old:subculture() or nil
        local d=state()
        if razed then
            d.losses=d.losses or {}
            d.losses[r:name()]={turn=cm:turn_number(),race=race}
        elseif race==third.grn then
            fourth.record("orc",r)
            d.conquerors=d.conquerors or {}
            d.conquerors[r:name()]=ctx:character():faction():name()
        end
    end
    function fifth.transfer(ctx,r)
        if not ctx.previous_faction then return end
        local d,key=state(),r:name()
        if d.conquerors and d.conquerors[key] and
            (r:is_abandoned() or d.conquerors[key]~=r:owning_faction():name()) then
            d.history.orc[key],d.conquerors[key]=nil,nil
        end
        if not r:is_abandoned() then
            if d.losses then d.losses[key]=nil end
            local s,home=current("refugees")
            if s and s.phase=="refugees" then
                for _,ruin in ipairs(s.ruins) do
                    if ruin.key==key then s.resettled=true ready(s,home) break end
                end
            end
        end
        for _,kind in ipairs({"residence","cauldron"}) do
            local s,home=current(kind)
            if s and home:province_name()==r:province_name() then fifth.sync(s,home) end
        end
    end
    function fifth.cleanse(c,r)
        if not c:has_trait("ulu_inquisitor") then return end
        local k=dominant(r,false)
        if k then change(r,k,-30) end
        local target
        each(r:foreign_slot_managers(),function(m)
            if foreign(m,"_slot_set_%a%a%a_cult") and c:faction():at_war_with(m:faction()) then
                local id=m:faction():command_queue_index()
                if not target or id<target then target=id end
            end
        end)
        if target then cm:remove_faction_foreign_slots_from_region(target,r:cqi()) end
    end
    local function investigation(ctx,settlement)
        if not (ctx:mission_result_success() or ctx:mission_result_critial_success()) or ctx.ability and ctx:ability()=="assist_army" then return end
        local c=ctx:character()
        if not cm:char_is_agent(c) then return end
        local target=settlement and ctx.garrison_residence and ctx:garrison_residence() or ctx.target_character and ctx:target_character()
        if not target or target:is_null_interface() then return end
        local r
        if settlement or target:has_region() then r=target:region()
        elseif c:has_region() then r=c:region() end
        if not r or r:is_null_interface() then return end
        if not settlement and cm:char_is_agent(target) and ctx:mission_result_critial_success()
            and ctx:agent_action_key():match("assassinate") then fourth.record("murder",r) end
        if c:faction():name()~=target:faction():name() then fifth.cleanse(c,r) end
    end

    -- Track each defeated field force separately. Garrison losses and a
    -- retreat do not count. The losing army may disappear just after battle.
    function fifth.pending(pb)
        local s=current("warshrine")
        if not s or s.phase~="warshrine" or s.count>=3 then return end
        s.field={}
        for _,side in ipairs({"attacker","defender"}) do
            for i=1,cm["pending_battle_cache_num_"..side.."s"](cm) do
                local _,id=cm["pending_battle_cache_get_"..side](cm,i)
                local mf=id and cm:get_military_force_by_cqi(id)
                if mf and not mf:is_null_interface() and not mf:is_armed_citizenry() then s.field[tostring(id)]=true end
            end
        end
    end
    function fifth.count(s,r)
        if not s.defeated or s.phase~="warshrine" then return end
        for key,host in pairs(s.defeated) do
            local f=cm:get_faction(host)
            local alive=false
            if f and not f:is_null_interface() and not f:is_dead() then
                each(f:military_force_list(),function(mf)
                    if tostring(mf:command_queue_index())==key then alive=true end
                end)
            end
            if not alive and s.count<3 then
                s.count=s.count+1
                if s.count==3 then incident(r,"summons") end
            end
        end
        s.defeated=nil
        fifth.sync(s,r)
    end
    function fifth.battle(pb,r,winners,targets)
        if r then
            local camp=current("pilgrims")
            if camp and camp.key==r:name() and winners[camp.owner] and pb:defender_won()
                and pb:has_contested_garrison() and cm:pending_battle_cache_faction_is_defender(camp.owner) then
                chapel(camp,r)
            end
            local side=pb:attacker_won() and "defender" or "attacker"
            local get=cm["pending_battle_cache_get_"..side.."_units"]
            if get then
                for i=1,cm["pending_battle_cache_num_"..side.."s"](cm) do
                    local _,_,faction=cm["pending_battle_cache_get_"..side](cm,i)
                    if fifth.chaos[faction] then
                        for _,row in ipairs(get(cm,i) or {}) do
                            if row.unit_key:match("^wh3_dlc20_chs_mon_warshrine") then
                                fourth.record("altar",r)
                                break
                            end
                        end
                    end
                end
            end
        end
        local s,home=current("warshrine")
        if not s or s.phase~="warshrine" or not s.field or not winners[s.owner] then return end
        s.defeated=s.defeated or {}
        for id,name in pairs(targets) do
            if s.field[tostring(id)] then s.defeated[tostring(id)]=name end
        end
        s.field=nil
        cm:callback(function() if active(s) then fifth.count(s,home) end end,0.3)
    end
    function fifth.listen()
        local function on(name,fn)
            core:add_listener("ulu_fifth_"..name,name,true,fn,true)
        end
        on("CharacterPerformsSettlementOccupationDecision",occupation)
        on("UnitTrained",fifth.trained)
        on("MilitaryForceInfectionEvent",function(ctx)
            if not ctx:is_removed() then infected() end
        end)
        on("RegionInfectionEvent",function(ctx)
            if not ctx:is_removed() then infected() return end
            local plague=ctx:plague()
            if plague:is_null_interface() then return end
            local creator=plague:creator_faction()
            if plague:plague_record():match("_nur_") or
                (creator and not creator:is_null_interface() and creator:subculture()==fifth.nurgle) then
                fourth.record("fever",ctx:target_region())
            end
        end)
        on("CharacterCharacterTargetAction",function(c) investigation(c,false) end)
        on("CharacterGarrisonTargetAction",function(c) investigation(c,true) end)
        on("ForeignSlotManagerCreatedEvent",function(c)
            local data=state()
            if data.seals then data.seals[c:region():name().."/"..c:requesting_faction():name()]=nil end
        end)
        on("ForeignSlotManagerRemovedEvent",function(c)
            if c:owner():name()~=owner and c:owner():subculture()==fifth.skaven then collapsed(c) end
        end)
        on("BuildingCompleted",function()
            local s,r=current("refugees")
            if s then ready(s,r) end
        end)
        on("PooledResourceChanged",function(c)
            local k=c:resource():key()
            if k=="wh3_main_corruption_skaven" and current("burrow") then
                cm:callback(function()
                    local s,r=current("burrow")
                    if s and not s.initial then breach(s,r) end
                end,0.1)
            elseif k=="wh3_main_corruption_nurgle" and current("cauldron") then
                cm:callback(function()
                    local s,r=current("cauldron")
                    if s and not s.initial then ladle(s,r) end
                end,0.1)
            end
        end)
    end
end
