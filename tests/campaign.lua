-- Run the game's placement, removal, transfer and persistence callbacks.
-- Only the engine interfaces, event dispatcher and random outcomes are staged.
local site = "wh3_main_combi_region_marienburg"
local owner = "wh3_main_rogue_minor_cults"
local house = "mc_cult_of_haendryk"
local old = "mc_cult_of_myrmidia"
local pawn = "mc_peg_street_pawnshop"
local purple = "mc_purple_hand"
local function yes() return true end
local function no() return false end
local function nothing() end
local function copy(t)
    if type(t) ~= "table" then return t end
    local c = {}
    for k,v in pairs(t) do c[k] = copy(v) end
    return c
end

out = nothing
is_number = function(v) return type(v) == "number" end
script_error = error
dofile("lib_weighted_list.lua")

local expanded = arg[1] == "expanded"
local now, values, control, capital, port, ruined
local player = {name=function() return "wh_main_emp_empire" end, is_human=yes, is_factions_turn=yes, is_null_interface=no,
    subculture=function() return "wh_main_sc_emp_empire" end, command_queue_index=function() return 1 end}
local rogue = {name=function() return owner end, is_null_interface=no,
    command_queue_index=function() return 2 end, foreign_slot_managers=function() return {num_items=function() return 0 end} end}
local region = {name=function() return site end, is_null_interface=no, is_abandoned=no,
    owning_faction=function() return player end, cqi=function() return 3 end}
function region:garrison_residence() return {armed_citizenry_army=function()return {is_null_interface=yes} end} end
function region:characters_in_region() return {num_items=function() return 0 end} end
function region:public_order() return control end
function region:settlement()
    return {is_port=function() return port end, is_walled_settlement=yes, get_climate=function() return "climate_temperate" end,
        primary_slot=function() return {has_building=no} end}
end
region.adjacent_region_list = region.characters_in_region
region.slot_list, player.factions_met = region.characters_in_region, region.characters_in_region
region.gdp=function() return 600 end

function region:is_province_capital() return capital end
function region:province()
    return {regions=function() return {num_items=function() return 2 end,
        item_at=function(_, i)
            if i==0 then return region end
            return {is_abandoned=function() return ruined end, characters_in_region=region.characters_in_region,garrison_residence=region.garrison_residence}
        end} end}
end
local ctx = {faction=region.owning_faction, region=function() return region end,
    owner=function() return rogue end, remover=region.owning_faction}
local live, events, pending, incidents, effects, rolls, order, by_key
function region:has_effect_bundle(key) return effects[key] or false end
local function emit(event, context)
    for _, l in ipairs(events[event] or {}) do
        if l.test == true or l.test(context or ctx) then l.callback(context or ctx) end
    end
end
local function state(key) return by_key[key].saved_data end
local function index(key)
    for i, entry in ipairs(MINOR_CULT_LIST) do
        if entry.key == key then return i end
    end
    error("missing location "..key)
end
local function check(name, condition) assert(condition, name) print("PASS  "..name) end
local function turn()
    emit("FactionBeginTurnPhaseNormal")
    assert(#rolls == 0, "CA did not make the expected rolls")
end

function region:foreign_slot_manager_for_faction(key)
    assert(key == owner)
    return {is_null_interface=function() return not live end, slots=function()
        return {num_items=function() return 1 end, item_at=function()
            return {has_building=yes, building=function()
                for key,c in pairs(by_key) do
                    if c.slot_key==live then return key:sub(4).."_1" end
                end
            end}
        end}
    end}
end
function region:province_name() return "wh3_main_combi_province_the_wasteland" end
function region:is_contained_in_region_group() return false end
core = {svr_load_registry_string=nothing}
function core:add_listener(name, event, test, callback)
    events[event] = events[event] or {}
    table.insert(events[event], {test=test,callback=callback})
end
cm = {force_diplomacy=nothing, foreign_slot_set_reveal_to_faction=nothing,
    is_multiplayer=no, is_new_game=no, turn_number=function() return now end,
    set_saved_value=function(_,k,v) values[k]=v end, get_saved_value=function(_,k) return values[k] end,
    get_faction=function(_, key) if key == owner then return rogue end end,
    get_region=function(_, key) if key == site then return region end end,
    model=function(self) return self end, world=function(self) return self end,
    faction_list=function() return {num_items=function()return 0 end} end,
    shared_states_manager=function(self) return self end, get_state_as_bool_value=yes,
    region_manager=function(self) return self end, random_number=function() return 1 end,
    region_list=function() return {num_items=function() return 1 end,item_at=function() return region end} end}
function cm:callback(fn) fn() end
function cm:find_valid_spawn_location_for_character_from_settlement() return -1,-1 end
function cm:create_new_custom_effect_bundle(key)
    return {key=key, set_duration=nothing, add_effect=nothing}
end
function cm:apply_custom_effect_bundle_to_region(bundle) effects[bundle.key] = true end
cm.faction_by_key = cm.get_faction
cm.region_by_key = cm.get_region
function cm:random_percent(chance)
    local roll = table.remove(rolls, 1)
    assert(roll and math.abs(roll)==chance, "unexpected roll at "..chance.."%")
    return roll>0
end
function cm:shuffle_table(t)
    if not order then return end
    for i, entry in ipairs(t) do
        local item = type(entry)=="number" and MINOR_CULT_LIST[entry] or entry
        if item.key == order then t[i],t[1] = t[1],entry break end
    end
end
function cm:add_foreign_slot_set_to_region_for_faction(f,r,slot)
    assert(f==2 and r==3 and not live, "double occupancy")
    live = slot
end
function cm:remove_faction_foreign_slots_from_region(f,r)
    assert(f==2 and r==3 and live)
    live = nil
    emit("ForeignSlotManagerRemovedEvent")
end
function cm:apply_effect_bundle_to_region(bundle) effects[bundle]=true end
function cm:remove_effect_bundle_from_region(bundle) effects[bundle]=nil end
function cm:trigger_incident_with_targets(_, key) incidents[key] = (incidents[key] or 0)+1 end
local function append(kind,fn)
    local prev = pending[kind]
    pending[kind] = function(...)
        if prev then prev(...) end
        fn(...)
    end
end
function cm:add_pre_first_tick_callback(fn) append("pre",fn) end
function cm:add_post_first_tick_callback(fn) append("post",fn) end
function cm:add_saving_game_callback(fn) append("save",fn) end
function cm:add_loading_game_callback(fn) append("load",fn) end
function cm:save_named_value(key,value,save) save[key]=copy(value) end
function cm:load_named_value(key,default,save) return copy(save[key] or default) end

local function boot(modded, save)
    events, pending, incidents, effects, rolls, order, by_key = {}, {}, {}, {}, {}, nil, {}
    live = save and save.live
    now,values = save and save.now or 20,copy(save and save.values or {})
    control,capital,port,ruined = 0,true,true,false
    dofile("wh3_campaign_minor_cults.lua")
    for _, entry in ipairs(MINOR_CULT_LIST) do
        entry.cult = dofile(entry.key..".lua")
    end
    if modded then dofile("mod.lua") end
    if save then pending.load(save) end
    if pending.pre then pending.pre() end
    for _, entry in ipairs(MINOR_CULT_LIST) do
        assert(not by_key[entry.key], "duplicate location")
        by_key[entry.key] = entry.cult
    end
    add_minor_cults_listeners()
    if pending.post then pending.post() end
end
local function save()
    local snapshot = {live=live, now=now, values=copy(values)}
    pending.save(snapshot)
    return snapshot
end
local function place_old()
    spawn_minor_cult_by_key(site,old)
    assert(live and effects[by_key[old].effect_bundle])
    assert(by_key[house]:is_valid() == nil)
    cm:remove_faction_foreign_slots_from_region(2,3)
    assert(not live and not effects[by_key[old].effect_bundle] and incidents.wh3_main_minor_cult_myrmidia==1)
end

boot(false)
place_old()
check("vanilla still excludes the vacant settlement", MINOR_CULT_REGIONS[site]==old and by_key[house]:is_valid()==nil)
local snapshot = save()
boot(true,snapshot)
check("existing campaign repaired, old story stays completed", not MINOR_CULT_REGIONS[site] and state(old).region_key=="" and state(old).status==-1 and not next(incidents))
boot(true,save())
check("saving and loading keeps the settlement open", not MINOR_CULT_REGIONS[site] and state(old).status==-1)
boot(true)
place_old()
order,rolls=house,{8,15}
turn()
check("normal 8% roll and 15% Counting House roll place it in Marienburg", live==by_key[house].slot_key and MINOR_CULT_REGIONS[site]==house)
check("the old type cannot return and its removal incident ran once", not spawn_minor_cult(site,index(old)) and state(old).status==-1 and incidents.wh3_main_minor_cult_myrmidia==1)
boot(true,save())
check("loading protects the live replacement", live and MINOR_CULT_REGIONS[site]==house and state(house).region_key==site)
emit("RegionFactionChangeEvent")
check("transfer closes the replacement's events", not live and state(house).event_triggers==by_key[house].event_data.event_limit)
now = now+2
order,rolls="mc_cult_of_shallya",{8,5}
turn()
check("a third type can use the same settlement", live==by_key[order].slot_key and state(house).region_key=="")

boot(true)
spawn_minor_cult_by_key(site,old)
live = nil -- native slot removal without a demolition callback
order,rolls=house,{8,15}
turn()
check("orphaned STARTED record retired without a reward", live==by_key[house].slot_key and state(old).status==-1 and not incidents.wh3_main_minor_cult_myrmidia)

boot(true)
MINOR_CULT_REGIONS[site] = purple.."_extra"
live = "extra"
boot(true,save())
check("a surviving Purple Hand hideout is protected", MINOR_CULT_REGIONS[site]==purple.."_extra")
cm:remove_faction_foreign_slots_from_region(2,3)
boot(true,save())
check("a removed hideout reopens independently", not MINOR_CULT_REGIONS[site] and state(purple).status==0)

boot(true)
state(pawn).status, state(pawn).region_key = 2, site
MINOR_CULT_REGIONS[site] = pawn
boot(true,save())
check("the pawnbroker keeps its event origin without reserving a site", state(pawn).status==2 and state(pawn).region_key==site and not MINOR_CULT_REGIONS[site])
spawn_minor_cult_by_key(site,house)
emit("RegionFactionChangeEvent")
check("a sale or conquest ends the old story and cleans up the new occupant", state(pawn).region_key=="" and state(house).event_triggers==by_key[house].event_data.event_limit)

boot(true)
MINOR_CULT_REGIONS[site]="third_party"
MINOR_CULT_REGIONS.unknown=purple.."_extra"
boot(true,save())
check("unknown records and missing regions are left alone", MINOR_CULT_REGIONS[site]=="third_party" and MINOR_CULT_REGIONS.unknown)

boot(true)
local tested = 0
for _,entry in ipairs(MINOR_CULT_LIST) do
    local data = entry.cult.saved_data
    MINOR_CULT_REGIONS[site], data.region_key, data.status = entry.key, site, -1
    data.event_triggers, data.event_cooldown = 7, 3
    live = entry.cult.slot_key
    pending.post()
    assert(MINOR_CULT_REGIONS[site] == entry.key and data.region_key == site, entry.key)
    live = nil
    pending.post()
    assert(MINOR_CULT_REGIONS[site] == nil and data.region_key == "" and data.status == -1, entry.key)
    assert(data.event_triggers == 7 and data.event_cooldown == 3, entry.key)
    tested = tested+1
end
check("live and removed records checked for "..tested.." types", tested==(expanded and 111 or 40))

boot(true)
place_old()
emit("FactionBeginTurnPhaseNormal", {faction=function() return {is_human=no,name=function()return "ai" end} end})
check("AI turns do not run the placement cleanup", MINOR_CULT_REGIONS[site]==old)
events, pending = {}, {}
MINOR_CULT_LIST, MINOR_CULT_REGIONS = nil, nil
dofile("mod.lua")
pending.pre()
pending.post()
check("campaigns without the mechanic are skipped", not next(events))

if not expanded then return end

local beacon, loaf = "mc_ulu_beacon", "mc_ulu_loaf"
boot(true)
local cases = {
    {"beacon",5,8,function(on) port=on end},
    {"loaf",5,10,function(on) control=on and -1 or 0 end},
    {"exchange",5,10,function(on) ruined=on end},
    {"observatory",10,7,function(on) capital=on end},
    {"lanterns",8,8,function(on) control=on and 20 or 19 end},
    {"muster",12,7,function(on) capital=not on end}
}
for _, test in ipairs(cases) do
    local key = "mc_ulu_"..test[1]
    local cult = by_key[key]
    now = test[2] - 1
    test[4](true)
    assert(not cult:is_valid())
    now = now+1
    test[4](false)
    assert(not cult:is_valid())
    test[4](true)
    region.is_abandoned = yes
    assert(not cult:is_valid())
    region.is_abandoned = no
    assert(not cult:is_valid({[site]="occupied"}))
    live = "occupied"
    assert(not cult:is_valid())
    live = nil
    player.is_human = no
    assert(not cult:is_valid())
    player.is_human = yes
    rolls = {-test[3], test[3]}
    assert(not cult:is_valid() and cult:is_valid()==site and #rolls==0)
    spawn_minor_cult_by_key(site,key)
    boot(true,save())
    assert(live==by_key[key].slot_key and state(key).status==1 and MINOR_CULT_REGIONS[site]==key)
    cm:remove_faction_foreign_slots_from_region(2,3)
    boot(true,save())
    check(key.." checks its conditions, survives reload and frees the site", state(key).status==-1
        and state(key).region_key=="" and MINOR_CULT_REGIONS[site]==nil)
end

boot(true)
now,rolls=4,{-8}
turn()
check("no additional roll before turn five", not live)
now,rolls=5,{-8,-4}
turn()
check("failed normal and bonus rolls leave the settlement alone", not live)
now,order,rolls=6,beacon,{-8,4,8}
turn()
check("a bonus attempt uses CA's slot and incident", live==by_key[beacon].slot_key and incidents.ulu_intro_beacon==1)
cm:remove_faction_foreign_slots_from_region(2,3)
boot(true,save())
now, order, rolls, control = 7, loaf, {8}, -5
turn()
check("bonus placement blocks both rolls next turn after a reload", not live and by_key[loaf].valid_from_turn==5)
now, rolls = 8, {8,10}
turn()
check("ordinary placement resumes after the break without a bonus roll", live==by_key[loaf].slot_key)
cm:remove_faction_foreign_slots_from_region(2,3)
boot(true,save())
now, order, rolls = 9, house, {8}
turn()
check("a normal placement also keeps the break on reload", not live and by_key[house].valid_from_turn==5)
now,rolls=10,{-8,4,15}
turn()
check("the extra pass also places vanilla types", live==by_key[house].slot_key)

local delay = state(house).event_cooldown
now,rolls = now+1, {-8}
turn()
check("the placement pause leaves CA's follow-up events running", delay>0 and state(house).event_cooldown==delay-1)

cm.get_state_as_bool_value=no
boot(true)
for _,entry in ipairs(MINOR_CULT_LIST) do
    if entry.shared_state_key then
        assert(entry.cult.saved_data.status==-1, entry.key)
    elseif entry.key~=beacon then
        entry.cult.saved_data.status=-1
    end
end
now,order,rolls=20,purple,{-8,12,8}
turn()
check("disabled campaign options stay out of the bonus search", state(purple).status==-1 and live==by_key[beacon].slot_key)
cm.get_state_as_bool_value=yes

for _, boundary in ipairs({{1,12},{20,12},{21,8},{25,8},{30,8},{31,4}}) do
    boot(true)
    local kept=0
    for _,item in ipairs(MINOR_CULT_LIST) do
        local cult=item.cult
        if kept<boundary[1] and (not cult.valid_subcultures or cult.valid_subcultures[player:subculture()])
            and cult.valid_from_turn<=now then kept=kept+1 else cult.saved_data.status=-1 end
    end
    rolls={-8,-boundary[2]}
    turn()
    check(("%d eligible, %d%% extra roll"):format(kept,boundary[2]),kept==boundary[1] and not live)
end
boot(true)
for key,item in pairs(by_key) do
    if key~=beacon then item.saved_data.status=-1 end
end
order,rolls=beacon,{8,-8,12,8}
turn()
check("a failed individual roll still qualifies for a second attempt", live==by_key[beacon].slot_key)
now = now+2
rolls={-8}
turn()
check("exhausted pool does not roll for extra attempts", not next(rolls))

boot(true)
now=40
local universal={}
for _,name in ipairs({"giant","renderers","cellars","waystone","curios","gallows","runaway",
                       "anvil","harpies","door","blackgrail","riddle","inn"}) do
    universal["mc_ulu_"..name]=true
end
for key,item in pairs(by_key) do if not universal[key] then item.saved_data.status=-1 end end
order,rolls="mc_ulu_door",{-8,12,4}
turn()
check("with only the thirteen worldwide sites left, the second roll is 12%",live==by_key[order].slot_key)
local seventh_worldwide = {footprint=10, pocket=15, derby=5, glass=20, strongbox=10, colours=10,
                           sawbones=15, altar=8, ribs=5, chains=25}
for _,boundary in ipairs({{5,2},{8,3},{10,6},{15,8},{20,9},{25,10}}) do
    boot(true)
    local n=0
    for slug,first in pairs(seventh_worldwide) do
        local c=by_key["mc_ulu_"..slug]
        assert(c.valid_from_turn==first and not c.valid_subcultures)
        now=first-1
        assert(not c:is_valid(MINOR_CULT_REGIONS))
        if first<=boundary[1] then n=n+1 end
    end
    check("worldwide openings, turn "..boundary[1].." adds "..boundary[2],n==boundary[2])
end
boot(true)
now=40
for k,v in pairs(by_key) do
    if not seventh_worldwide[k:sub(8)] then v.saved_data.status=-1 end
end
order,rolls="mc_ulu_derby",{-8,12,4}
turn()
check("a depleted pool containing only 61–70 uses 12%", live==by_key[order].slot_key)
now=20

do
    boot(true)
    local wreck = by_key.mc_ulu_wreck
    local get, list, choose = cm.get_region, cm.region_list, cm.random_number
    local inland = setmetatable({name=function() return "inland" end,
        is_province_capital=no, settlement=function() return {is_port=no} end}, {__index=region})
    function cm:get_region(key)
        if key=="inland" then return inland end
        return get(self,key)
    end
    function cm:region_list()
        return {num_items=function() return 2 end, item_at=function(_,i) return i==0 and region or inland end}
    end
    local choices = 0
    function cm:random_number(n) choices=choices+1 return n end
    now=4
    assert(not wreck:is_valid({}))
    now=5
    assert(not wreck:is_valid({[site]=true,inland=true}))
    live = by_key[house].slot_key
    assert(not wreck:is_valid({}))
    live,rolls=nil,{-4}
    assert(not wreck:is_valid({}) and #rolls==0 and choices==0)
    rolls={4}
    assert(wreck:is_valid({})=="inland" and #rolls==0 and choices==1)
    rolls={4}
    assert(wreck:is_valid({inland=true})==site and #rolls==0 and choices==2)
    check("Wreck opens on turn 5, one 4% roll across free inland and coastal sites", not wreck.valid_subcultures)
    cm.get_region,cm.region_list,cm.random_number=get,list,choose
end

-- Sample a fixed set of eligible settlements using the installed scripts'
-- own is_valid functions. Report the odds without simulating a full campaign.
boot(true)
local region_lookup, random_percent = cm.get_region, cm.random_percent
function cm:get_region(key) return region_lookup(self,key) or {is_null_interface=yes} end
function cm:get_corruption_value_in_region() return 0 end
cm.faction_list=region.characters_in_region
function player:faction_leader() return {has_trait=no} end
function region:province_name() return "wh3_main_combi_province_the_wasteland" end
function region:province()
    return {regions=function() return {num_items=function() return 3 end,
        item_at=function() return {is_abandoned=no, characters_in_region=region.characters_in_region,garrison_residence=region.garrison_residence} end} end}
end
local function sample(name, faction, subculture, expected)
    function player:name() return faction end
    function player:subculture() return subculture end
    cm.random_percent=yes
    local q0, q1, originals, additions = 1,1,0,0
    local rates, expanded, open = {}, {}, 0
    for _,entry in ipairs(MINOR_CULT_LIST) do
        local cult=entry.cult
        if cult.saved_data.status==0 and now>=cult.valid_from_turn
            and (not cult.valid_subcultures or cult.valid_subcultures[subculture]) then open=open+1 end
        if cult.saved_data.status==0 and cult:is_valid(MINOR_CULT_REGIONS) then
            table.insert(universal[entry.key] and expanded or rates, cult.chance_if_valid)
            local fail = 1-cult.chance_if_valid/100
            q1 = q1*fail
            if entry.key:find("^mc_ulu_") then
                additions=additions+1
            else
                originals=originals+1
                q0=q0*fail
            end
        end
    end
    local chances = {}
    function cm:random_percent(chance)
        table.insert(chances,chance)
        return false
    end
    turn()
    local bonus = chances[2]
    assert(#chances==2 and chances[1]==8 and bonus==expected, name.." "..tostring(bonus))
    assert(#expanded==11)
    print("POOL",name,open,table.concat(rates,","),table.concat(expanded,","))
    local base = 0.08*(1-q0)
    local preview = 1-(1-0.08*(1-q1))*(1-bonus/100*(1-q1))
    assert(originals>0 and additions==21+(name=="Reikland" and 5 or 2) and preview>base)
    print(("%s, turn 20, free port capital at 0 Control: %d original + %d added candidates. " ..
        "Mean turns to first discovery %.3f -> %.3f."):format(name, originals, additions, 1/base, 1/preview))
end
sample("Reikland", "wh_main_emp_empire", "wh_main_sc_emp_empire", 4)
sample("Lizardmen", "wh2_main_lzd_hexoatl", "wh2_main_sc_lzd_lizardmen", 4)
sample("Dark Elves", "wh2_main_def_naggarond", "wh2_main_sc_def_dark_elves", 4)
sample("Greenskins", "wh_main_grn_greenskins", "wh_main_sc_grn_greenskins", 4)
cm.get_region, cm.random_percent = region_lookup, random_percent
