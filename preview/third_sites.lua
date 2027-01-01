-- Recent battles open a normal search window. Only discovery spends the type.
do
    local conditions = third.conditions
    local emp, brt, ksl = "wh_main_sc_emp_empire", "wh_main_sc_brt_bretonnia", "wh3_main_sc_ksl_kislev"
    local ogr, cth = "wh3_main_sc_ogr_ogre_kingdoms", "wh3_main_sc_cth_cathay"
    local dwf, lzd = "wh_main_sc_dwf_dwarfs", "wh2_main_sc_lzd_lizardmen"
    third.dwf, third.grn, third.tmb = dwf, "wh_main_sc_grn_greenskins", "wh2_dlc09_sc_tmb_tomb_kings"
    local function set(...)
        local t = {}
        for _, key in ipairs({...}) do t[key] = true end
        return t
    end
    allowed.cask = set(emp, brt, ksl, dwf, ogr)
    allowed.loft = set(emp, brt, ksl, dwf)
    allowed.kitchen = set(emp, brt, ksl, cth, dwf, ogr)
    -- Keep exclusion-only types open to additional playable cultures.
    third.excluded = {arrears=dwf, plaque=lzd}
    local inns = set("wh_main_emp_tavern", "wh_main_brt_tavern", "wh_main_dwf_tavern",
        "wh_main_dwf_resource_beer", "wh3_main_ksl_growth_recruit_cost", "wh_main_special_ubersreik_inn",
        "wh2_main_special_brewery", "wh2_main_special_smithys_tavern", "wh3_main_cth_growth_yin_1")
    local farms = set("wh_main_emp_farm_basic", "wh_main_brt_farm", "wh_main_brt_farm_extra",
        "wh_main_dwf_farm", "wh3_main_ksl_growth_xp", "wh3_main_ogr_farm")
    local function has_inn(r, farm)
        local slots = r:slot_list()
        for i = 0, slots:num_items()-1 do
            local slot = slots:item_at(i)
            if slot:has_building() then
                local key = slot:building():name()
                local chain = key:gsub("_%d+$", "")
                if inns[key] or inns[chain] or (farm and (farms[chain] or chain:match("_resource_pastures?$"))) then
                    return true
                end
            end
        end
        return false
    end
    local function trade(f, race)
        local list = cm:model():world():faction_list()
        for i = 0, list:num_items()-1 do
            local other = list:item_at(i)
            if other:subculture() == race and not other:is_dead() and f:trade_agreement_with(other) then return true end
        end
        return false
    end
    function third.contact(f)
        local list = f:factions_met()
        for i = 0, list:num_items()-1 do
            local other = list:item_at(i)
            if other:subculture() == dwf and not other:is_dead() then return true end
        end
        return false
    end
    local function area(r, name) return r:is_contained_in_region_group("cai_region_hint_area_" .. name) end
    local crossings = set("bamboo_crossing", "bridge_of_heaven", "altdorf", "grunburg", "kemperbad",
        "wurtbad", "ubersreik", "talabheim", "bechafen", "nuln", "marienburg", "krugenheim",
        "kappelburg", "praag", "kislev")
    local tombs = set("great_mortis_delta", "land_of_the_dead", "shifting_sands",
        "the_cracked_land", "crater_of_the_waking_dead")
    conditions.cask = function(r) return has_inn(r, false) end
    local barred = set("wh_main_sc_chs_chaos", "wh3_main_sc_dae_daemons", "wh3_main_sc_kho_khorne",
        "wh3_main_sc_nur_nurgle", "wh3_main_sc_tze_tzeentch", "wh3_main_sc_sla_slaanesh",
        "wh_dlc03_sc_bst_beastmen", "wh_dlc08_sc_nor_norsca", "wh3_dlc23_sc_chd_chaos_dwarfs",
        "wh2_main_sc_skv_skaven", third.grn)
    function third.may_hold(race) return not barred[race] end
    function third.record_loss(r)
        local d = state()
        d.slayer_provinces = d.slayer_provinces or {}
        d.slayer_provinces[r:province_name()] = true
    end
    function third.migrate_losses()
        local d = state()
        for key in pairs(d.slain or {}) do
            local r = cm:get_region(key)
            if r and not r:is_null_interface() then third.record_loss(r) end
        end
        d.slain = nil
    end
    conditions.cairn = function(r) return (state().slayer_provinces or {})[r:province_name()] end
    conditions.gyro = function(r) return fought(state().flight or {}, r) end
    conditions.zoo = function(r)
        return (r:is_province_capital() or r:settlement():is_port()) and r:gdp() >= 1000
    end
    conditions.loft = function(r)
        local slot, f = r:settlement():primary_slot(), r:owning_faction()
        return slot:has_building() and slot:building():building_level() >= 2 and (f:subculture()==emp or trade(f, emp))
    end
    conditions.kitchen = function(r) return has_inn(r, true) end
    conditions.arrears = function(r)
        return r:owning_faction():subculture() ~= dwf and crossings[r:name():gsub("^wh3_main_combi_region_", "")]
            and third.contact(r:owning_faction())
    end
    conditions.plaque = function(r)
        local f = r:owning_faction()
        return f:subculture() ~= lzd and (r:is_province_capital() or r:settlement():is_port())
            and (area(r,"lustria") or area(r,"southlands") or trade(f, lzd))
    end
    conditions.guardians = function(r)
        return r:settlement():is_walled_settlement() and (area(r,"nehekhara") or
            tombs[r:province_name():gsub("^wh3_main_combi_province_", "")])
    end
    conditions.brood = function(r)
        if r:is_province_capital() then return false end
        if r:settlement():get_climate()=="climate_mountain" or area(r,"badlands") then return true end
        local list = r:adjacent_region_list()
        for i = 0, list:num_items()-1 do
            local other = list:item_at(i)
            if not other:is_abandoned() and other:owning_faction():subculture()==third.grn then return true end
        end
        return false
    end
end
