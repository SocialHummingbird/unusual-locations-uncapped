local code=io.read("*a")
local function unit(key, hp, deployed)
    local u={hp=hp,here=deployed,changes={}}
    function u:type()return key end
    function u:is_deployed()return self.here end
    function u:number_of_men_alive()return self.hp>0 and 1 or 0 end
    function u:unary_hitpoints()return self.hp end
    function u:disable_special_ability(k,off)
        table.insert(self.changes,k..":"..tostring(off))
    end
    return u
end
local main=unit("ulu_skv_mon_locksmith",1,true)
local reinforcement=unit("ulu_skv_mon_locksmith",.3,false)
local other=unit("wh2_main_skv_mon_hell_pit_abomination",.1,true)
local watch,removed
bm={}
function bm:num_alliances()return 1 end
function bm:num_armies_in_alliance()return 1 end
function bm:num_reinforcing_armies_for_army_in_alliance()return 1 end
function bm:get_scriptunits_for_army(i,j,k)
    local group=k and {reinforcement} or {main,other}
    return {count=function()return #group end,item=function(_,n)return {unit=group[n]} end}
end
function bm:register_phase_change_callback(phase,fn)assert(phase=="Deployment") fn() end
function bm:repeat_callback(fn,ms,key)watch=fn end
function bm:remove_process(k)removed=k end
local function battle()assert(loadstring(code))()end
battle()
for _,hp in ipairs({1,.7,.5}) do main.hp=hp watch() assert(#main.changes==1) end
for _,hp in ipairs({.499,.9,.3,0}) do main.hp=hp watch() end
local expected="ulu_lock_pens:true,ulu_lock_irons:true,ulu_lock_pens:false"
assert(table.concat(main.changes,",")==expected and #other.changes==0)
assert(#reinforcement.changes==1 and not removed)
reinforcement.here=true watch()
assert(table.concat(reinforcement.changes,",")==expected and removed=="ulu_check_irons")
main.hp,main.changes=.2,{}
battle()
watch()
assert(table.concat(main.changes,",")==expected)
print("PASS  Locksmith at half, below half, after healing, wounded arrivals and a second battle")
