-- A local hiring order is separate from the faction's native recruitment
-- pool. Save only the IDs of units actually supplied by this site.
do
    local orders={
        regulars={key="wh3_main_ogr_inf_maneaters_3",name="Maneaters (Ogre Pistols)",cap=2},
        brood={key="wh_dlc06_grn_inf_squig_herd_0",name="Squig Herd",food=1},
        colossal={key="wh3_dlc26_grn_mon_colossal_squig",name="Colossal Squig",food=3,cap=1}
    }
    -- Do not prune the saved ledger from a local selection callback.
    local function fielded(s,order)
        local live,n={},0
        if s.hired then
            each(cm:get_faction(s.owner):military_force_list(),function(force)
                each(force:unit_list(),function(u)
                    local id=tostring(u:command_queue_index())
                    if s.hired[id] and u:unit_key()==order.key then live[id]=true n=n+1 end
                end)
            end)
        end
        return n,live
    end
    function third.colossal_in_service(s)
        return fielded(s, orders.colossal) > 0
    end
    function third.vacancies(s)
        local spec=orders[s.phase]
        return spec.cap-fielded(s,spec)-(s.stock or 0)
    end
    function third.spend(s,n)
        s.count=s.count-n
    end
    local function grant(c,spec)
        local list=c:military_force():unit_list()
        if list:num_items()>=20 then return end
        local before={}
        each(list,function(u) before[u:command_queue_index()]=true end)
        cm:grant_unit_to_character(cm:char_lookup_str(c),spec.key)
        local added
        each(c:military_force():unit_list(),function(u)
            if not before[u:command_queue_index()] and u:unit_key()==spec.key then added=u end
        end)
        if not added then return end
        if spec.rank and added:experience_level()<spec.rank then
            cm:add_experience_to_unit(added,spec.rank-added:experience_level())
        end
        return tostring(added:command_queue_index())
    end
    local function source(c)
        if not c or c:is_null_interface() or not cm:char_is_general_with_army(c) or not c:has_region()
            or c:military_force():is_armed_citizenry() or not c:faction():is_factions_turn() then return end
        local s=state().sites[c:region():name()]
        if s and s.owner==c:faction():name() and orders[s.phase] and active(s) then return s end
    end
    local function available(s,kind,f)
        if kind~=s.phase and not (kind=="colossal" and s.phase=="brood") then return false end
        if s.kind=="brood" and f:subculture()~=third.grn then return false end
        if kind=="regulars" then return (s.stock or 0)>0 end
        local spec=orders[kind]
        return spec and (not spec.food or s.count>=spec.food) and (not spec.cap or fielded(s,spec)<spec.cap)
    end
    local selected,buttons,requests=nil,{},{}
    local function hide()
        for _,b in pairs(buttons) do b:SetVisible(false) end
        requests={}
    end
    function third.refresh_ui()
        hide()
        if not selected then return end
        local c=cm:get_character_by_cqi(selected)
        local s=source(c)
        if not s or cm:get_local_faction_name(true)~=s.owner then return end
        local f,idx=c:faction(),0
        for _,kind in ipairs({s.phase,"colossal"}) do
            if available(s,kind,f) then
                local spec=orders[kind]
                idx=idx+1
                local id="ulu_enlist_"..idx
                local b=core:get_or_create_component(id,"ui/templates/square_medium_text_tab_toggle",core:get_ui_root())
                buttons[id]=b
                local cost=spec.cost and (spec.cost.." gold") or spec.food and
                    (spec.food==1 and "1 brood" or "3 broods") or "free"
                local full=c:military_force():unit_list():num_items()>=20
                local poor=spec.cost and f:treasury()<spec.cost
                local tip=full and "This army has no space." or poor and "Insufficient funds." or
                    ("Hire "..spec.name..(spec.rank and " at rank "..spec.rank or "").." here. Normal upkeep applies.")
                b:SetDockingPoint(2)
                b:SetDockOffset(0,92+(idx-1)*40)
                b:SetCanResizeWidth(true)
                b:SetCanResizeHeight(true)
                b:Resize(338,36,true)
                b:SetVisible(true)
                b:SetState((full or poor) and "inactive" or "active")
                b:SetStateText(spec.name.."  ·  "..cost,"")
                b:SetTooltipText(tip,"",true)
                if not full and not poor then requests[id]=kind end
            end
        end
    end
    function third.hire(c,faction_id,kind)
        local s=source(c)
        if not s or c:faction():command_queue_index()~=faction_id or not available(s,kind,c:faction()) then return end
        local spec=orders[kind]
        if spec.cost and c:faction():treasury()<spec.cost then return end
        local _,live=fielded(s,spec)
        local id=grant(c,spec)
        if not id then return end
        if spec.cost then cm:treasury_mod(s.owner,-spec.cost) end
        if spec.cap then s.hired=live live[id]=true end
        if spec.food then third.spend(s,spec.food)
        elseif kind=="regulars" then s.stock=s.stock-1 end
        third.sync(s,c:region())
        third.refresh_ui()
        return true
    end
    function third.hiring(listen)
        local function select_lord(ctx)
            local c=ctx:character()
            if c:is_null_interface() or c:faction():name()~=cm:get_local_faction_name(true) then return end
            selected=c:command_queue_index()
            third.refresh_ui()
        end
        listen("CharacterSelected",true,select_lord)
        listen("CharacterFinishedMovingEvent",true,function(ctx)
            if selected and ctx:character():command_queue_index()==selected then third.refresh_ui() end
        end)
        listen("CharacterDeselected",true,function() selected=nil hide() end)
        listen("FactionTurnEnd",true,function() selected=nil hide() end)
        listen("ComponentLClickUp",function(ctx) return requests[ctx.string]~=nil end,function(ctx)
            local c=cm:get_character_by_cqi(selected)
            local kind=requests[ctx.string]
            if source(c) then
                CampaignUI.TriggerCampaignScriptEvent(c:faction():command_queue_index(),"ulu_hire_"..selected.."_"..kind)
            end
        end)
        listen("UITrigger",function(ctx) return ctx:trigger():match("^ulu_hire_")~=nil end,function(ctx)
            local id,kind=ctx:trigger():match("^ulu_hire_(%d+)_(%a+)$")
            if id and orders[kind] then third.hire(cm:get_character_by_cqi(tonumber(id)),ctx:faction_cqi(),kind) end
        end)
    end
end
