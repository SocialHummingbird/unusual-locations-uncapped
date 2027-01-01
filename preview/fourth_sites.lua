-- Only discoveries consume a type. History is recorded even where a slot is occupied.
do
    local dc = "wh3_dlc23_sc_chd_chaos_dwarfs"
    local de = "wh2_main_sc_def_dark_elves"
    fourth.slavers = {[de]=true, [dc]=true}
    fourth.ogres = "wh3_main_sc_ogr_ogre_kingdoms"
    allowed.prophet, allowed.saint = imperial, imperial
    allowed.bell = {wh_main_sc_dwf_dwarfs=true, wh3_main_sc_cth_cathay=true}
    for k in pairs(imperial) do allowed.bell[k]=true end

    local function buildings(r, match)
        local list=r:slot_list()
        for i=0,list:num_items()-1 do
            local slot=list:item_at(i)
            if slot:has_building() and match(slot:building():name()) then return true end
        end
        return false
    end
    function fourth.faith(r)
        return buildings(r,function(k)
            return k:match("_emp_worship_") or k:match("_brt_worship_") or k:match("_ksl_city_temple_")
                or k:match("_ksl_temple_") or k:match("_temple_of_") or k:match("_cathedral_of_")
                or k:match("_chapel_of_") or k:match("_shrine_of_")
        end)
    end
    function fourth.farm(r)
        return buildings(r,function(k)
            return k:match("_farm_") or k:match("_farms_") or k:match("_pastures?_")
                or k:match("_ksl_growth_xp_") or k:match("_fields_") or k:match("_farmland_")
        end)
    end
    function fourth.record(event,r)
        local data=state()
        data.history=data.history or {}
        local book=data.history
        book[event]=book[event] or {}
        book[event][r:name()]=cm:turn_number()
    end
    local function saw(event,r)
        local h=state().history
        return h and h[event] and fought(h[event],r)
    end
    function fourth.permitted(key,race)
        if key=="cairn" then return third.may_hold(race) end
        return third.excluded[key]~=race and (key~="market" or not fourth.slavers[race])
    end
    fourth.conditions={
        bell=function(r) return r:is_province_capital() and corruption(r,"skaven")>=10 end,
        prophet=function(r) return r:public_order() < -25 or saw("sack",r) end,
        nest=function(r) return r:settlement():get_climate()=="climate_mountain"
            or r:is_contained_in_region_group("cai_region_hint_area_badlands") end,
        tank=function(r) return saw("steam",r) end,
        ice=function(r) return r:settlement():get_climate()=="climate_frozen" end,
        range=function(r)
            if r:is_province_capital() then return false end
            if r:owning_faction():subculture()==third.grn then return true end
            local list=r:adjacent_region_list()
            for i=0,list:num_items()-1 do
                local adj=list:item_at(i)
                if not adj:is_abandoned() and adj:owning_faction():subculture()==third.grn then return true end
            end
            return false
        end,
        saint=fourth.faith,
        field=function(r) return saw("dead",r) end,
        maw=function(r) return saw("ogres",r) end,
        market=function(r) return saw("slavers",r) end
    }
end
