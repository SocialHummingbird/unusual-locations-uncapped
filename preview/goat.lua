-- The commission belongs to the follower, not the general currently carrying it.
do
    local current,token=batch.current,seventh.token
    local mascot="ulu_mascot"
    seventh.ranks={"Regimental Mascot","Lance Corporal","Sergeant","Sergeant Major","Lieutenant","Colonel","General"}
    local rewards={"helmet","bell","shoes","book","medal"}
    local function equip(c,career,i)
        local key="ulu_goat_"..rewards[i]
        if career[key] then return end
        if not c:has_ancillary(key) then cm:force_add_ancillary(c,key,true,false) end
        career[key]=c:has_ancillary(key) or c:faction():ancillary_exists(key)
    end
    function seventh.officer(f)
        local career=(state().goats or {})[f:name()]
        if not career then return end
        each(f:character_list(),function(c)
            if c:character_subtype_key()~="ulu_unslain_goat" or c:is_wounded() then return end
            career.id=c:command_queue_index()
            equip(c,career,1)
            if career.wins>=10 then equip(c,career,2) end
            if career.horse>=3 then equip(c,career,3) end
            if career.mages>=5 then equip(c,career,4) end
            if c:rank()>=40 then equip(c,career,5) end
            if c:rank()>=20 and not career.unlocked then
                fourth.award({kind="altar",owner=f:name()})
                career.unlocked=true
                local home=f:home_region()
                if home and not home:is_null_interface() then incident(home,"witnesses") end
            end
        end)
    end
    function seventh.issue(s,r,c)
        if s.issued or s.consumed or (state().goats or {})[s.owner] then return end
        cm:force_add_ancillary(c,mascot,true,false)
        if not c:has_ancillary(mascot) and not c:faction():ancillary_exists(mascot) then return end
        s.issued=true
        incident(r,"mascot")
        seventh.bearer(s,r)
    end
    local function strip(c)
        if c:trait_level("ulu_seniority")>0 then cm:force_remove_trait(cm:char_lookup_str(c),"ulu_seniority") end
    end
    function seventh.bearer(s,r)
        local holder
        each(r:owning_faction():character_list(),function(c)
            if not c:is_wounded() and c:has_ancillary(mascot) then
                holder=c
                if c:trait_level("ulu_seniority")~=s.count+1 then
                    strip(c)
                    cm:force_add_trait(cm:char_lookup_str(c),"ulu_seniority",false,s.count+1)
                end
            else strip(c) end
        end)
        return holder
    end
    function seventh.take(s)
        local f=cm:get_faction(s.owner)
        if f and not f:is_null_interface() then
            each(f:character_list(),strip)
            cm:force_remove_ancillary_from_faction(f,mascot)
        end
        s.consumed=true
    end
    function seventh.promote(s,r,choice)
        if s.consumed or not s.issued then return false end
        local f=r:owning_faction()
        if choice==0 then
            if not transform(s,"goatshrine") then return false end
            seventh.take(s)
            fourth.award(s)
            return true
        end
        local data=state()
        data.goats=data.goats or {}
        if not data.goats[s.owner] then
            local x,y=cm:find_valid_spawn_location_for_character_from_settlement(s.owner,s.key,false,true,9)
            if not x or x<0 then return false end
            local c=cm:create_agent(s.owner,"champion","ulu_unslain_goat",x,y,true)
            if not c or c:is_null_interface() then return false end
            local lookup=cm:char_lookup_str(c)
            data.goats[s.owner]={id=c:command_queue_index(),wins=0,horse=0,mages=0}
            cm:change_character_custom_name(c,"The Unslain Goat","","","")
            cm:set_character_immortality(lookup,true)
            cm:force_add_trait(lookup,"ulu_commission",true,1)
            cm:add_agent_experience(lookup,math.max(0,7-c:rank()),true)
        end
        if not close(s) then return false end
        seventh.officer(f)
        return true
    end
    -- Record participation before destroyed armies disappear. Reinforcements
    -- can own a standard independently of the primary field army.
    function seventh.pending()
        if not state().worldwide then return end
        local fields={}
        for _,side in ipairs({"attacker","defender"}) do
            for i=1,cm["pending_battle_cache_num_"..side.."s"](cm) do
                local _,id,name=cm["pending_battle_cache_get_"..side](cm,i)
                local mf=id and cm:get_military_force_by_cqi(id)
                if mf and not mf:is_null_interface() and not mf:is_armed_citizenry() then
                    local a={owner=name,side=side,casters={},men=0,cav=0}
                    each(mf:character_list(),function(c)
                        if c:has_ancillary(mascot) then a.carrier=true end
                        if c:character_subtype_key()=="ulu_unslain_goat" then a.goat=true end
                        if c:is_caster() then a.casters[token(c)]=true end
                    end)
                    each(mf:unit_list(),function(u)
                        if seventh.prices[u:unit_key()] then
                            a.men=a.men+1
                            if u:is_unit_in_set("cavalry_units") or u:unit_category()=="cavalry" then a.cav=a.cav+1 end
                        end
                    end)
                    fields[tostring(id)]=a
                end
            end
        end
        state().seven_battle=fields
    end
    function seventh.battle()
        local fields=state().seven_battle
        if not fields then return end
        state().seven_battle=nil
        local altar,r=current("altar")
        local cairn,home=current("colours")
        local won={}
        for _,a in pairs(fields) do
            if a.owner and cm:pending_battle_cache_faction_won_battle(a.owner) then
                if a.carrier and altar and a.owner==altar.owner and altar.phase=="altar" and altar.count<6 then
                    altar.count=altar.count+1
                    seventh.bearer(altar,r)
                    if altar.count==6 then offer(altar,r,"altar") end
                end
                local career=a.goat and (state().goats or {})[a.owner]
                if career and not won[a.owner] then
                    won[a.owner]=true
                    career.wins=career.wins+1
                    local distinct={}
                    for _,enemy in pairs(fields) do
                        if enemy.side~=a.side then
                            if enemy.men>0 and 2*enemy.cav>=enemy.men then career.horse=career.horse+1 end
                            for id in pairs(enemy.casters) do distinct[id]=true end
                        end
                    end
                    for _ in pairs(distinct) do career.mages=career.mages+1 end
                    seventh.officer(cm:get_faction(a.owner))
                end
            elseif cairn and a.owner==cairn.owner and cairn.count<5 then
                cairn.count=cairn.count+1
                region_effect(home,"seven_standard",0,{{"wh_main_effect_force_all_campaign_experience_base_all","region_to_province_own",cairn.count}})
            end
        end
    end
    function seventh.recover(f)
        local s=current("sawbones")
        local outside=state().outside or {}
        if not (s and s.owner==f:name()) and not next(outside) then return end
        each(f:character_list(),function(c)
            local id=token(c)
            if not c:is_wounded() and outside[id]==f:name() then
                outside[id]=nil
                local n=3-c:trait_points("wh3_main_trait_wounded")
                if n>0 then cm:force_add_trait(cm:char_lookup_str(c),"wh3_main_trait_wounded",true,n) end
            end
            if not s or s.owner~=f:name() then return end
            if c:is_wounded() then s.patients[id]=true
            elseif s.patients[id] then
                s.patients[id]=nil
                for i=1,10 do if c:trait_level("ulu_operation_"..i)>0 then return end end
                if cm:model():random_percent(50) then
                    cm:force_add_trait(cm:char_lookup_str(c),"ulu_operation_"..cm:random_number(10),true,1)
                end
            end
        end)
    end
end
