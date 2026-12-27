-- Preserve the qualifying history even if the settlement already has a site.
do
    fifth.skaven="wh2_main_sc_skv_skaven"
    fifth.nurgle="wh3_main_sc_nur_nurgle"
    allowed.pilgrims,allowed.residence=imperial,imperial
    allowed.refugees={}
    function fifth.set_origins()
        fifth.people={}
        for k,race in pairs(fifth.origin) do
            fifth.people[race]=k
            if k~="def" then allowed.refugees[race]=true end
        end
    end
    third.excluded.pit,third.excluded.burrow=third.grn,fifth.skaven
    local function recorded(event,r)
        local h=state().history
        return h and h[event] and fought(h[event],r)
    end
    function fifth.distance(a,b)
        return (a:logical_position_x()-b:logical_position_x())^2+(a:logical_position_y()-b:logical_position_y())^2
    end
    function fifth.ruins(r)
        local list={}
        local losses=state().losses
        if not losses then return list end
        each(r:adjacent_region_list(),function(town)
            local rec=losses[town:name()]
            if rec and town:is_abandoned() and rec.turn+recent>=cm:turn_number() then
                list[#list+1]={key=town:name(),id=town:cqi(),turn=rec.turn,race=rec.race,
                    distance=fifth.distance(r:settlement(),town:settlement())}
            end
        end)
        table.sort(list,function(a,b)
            if a.turn~=b.turn then return a.turn>b.turn end
            if a.distance~=b.distance then return a.distance<b.distance end
            return a.id<b.id
        end)
        return list
    end
    fifth.conditions={
        pilgrims=function(r) return recorded("relic",r) end,
        cauldron=function(r) return recorded("fever",r) end,
        pit=function(r) return recorded("orc",r) end,
        residence=function(r) return recorded("murder",r) end,
        burrow=function(r) return recorded("collapse",r) end,
        refugees=function(r) return #fifth.ruins(r)>=2 end,
        warshrine=function(r) return recorded("altar",r) end,
    }
end
