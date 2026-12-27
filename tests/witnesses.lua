-- Drive the packed deployment listener with controlled battle-unit interfaces.
local function unit(key, deployed)
    local u={key=key, deployed=deployed, hp=1, disabled={}, changes={}}
    function u:type() return self.key end
    function u:is_deployed() return self.deployed end
    function u:number_of_men_alive() return self.hp>0 and 1 or 0 end
    function u:unary_hitpoints() return self.hp end
    function u:disable_special_ability(k,off)
        self.disabled[k]=off
        self.changes[k]=(self.changes[k] or 0)+1
    end
    return u
end
local guard=unit("ulu_bst_inf_witnesses",true)
local enemy=unit("ulu_bst_inf_witnesses",true)
local decoy=unit("ulu_goat_echo",true)
local real=unit("ulu_unslain_goat",false)
bm={}
function bm:num_alliances() return 2 end
function bm:num_armies_in_alliance() return 1 end
function bm:num_reinforcing_armies_for_army_in_alliance(i) return i==1 and 1 or 0 end
function bm:get_scriptunits_for_army(i,j,k)
    local units=i==2 and {enemy} or (k and {real} or {guard,decoy})
    return {count=function() return #units end,item=function(_,n)return {unit=units[n]} end}
end
function bm:register_phase_change_callback(phase,callback)
    assert(phase=="Deployment")
    self.muster=callback
end
function bm:repeat_callback(callback,delay)
    assert(delay>0)
    self.poll=callback
end
assert(loadstring(io.read("*a"),"@ulu_witnesses.lua"))()
bm.muster()
local witness,protect,revenge="ulu_power_witness","ulu_power_protect","ulu_power_revenge"
decoy.hp=0
bm.poll()
assert(guard.disabled[witness] and guard.disabled[protect] and guard.disabled[revenge])
real.deployed=true
bm.poll()
assert(not guard.disabled[witness] and guard.disabled[protect])
real.hp=.50
bm.poll()
assert(guard.disabled[protect])
real.hp=.49
bm.poll()
real.hp=.75
bm.poll()
assert(not guard.disabled[protect] and not guard.disabled.wh_main_unit_passive_frenzy)
real.hp=0
bm.poll()
bm.poll()
assert(guard.disabled[witness] and not guard.disabled[revenge] and guard.changes[revenge]==2)
assert(enemy.disabled[witness] and enemy.disabled[protect] and enemy.disabled[revenge])
print("PASS  Witnesses ignore the decoy, react to deployment, injury and death once, and stay on their side")
