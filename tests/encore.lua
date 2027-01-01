-- Exercise the battle script from the built pack. The engine owns targeting
-- and range. The listener gates the aura and enforces the summon's lifetime.
local function list(...)
    local l = {...}
    function l:count() return #self end
    function l:item(i) return self[i] end
    return l
end

local function unit(id, key)
    local u = {alive=100, deployed=true, fighting=false, changes=0}
    function u:unique_ui_id() return id end
    function u:type() return key or "ulu_wef_inf_spectral_wardancers" end
    function u:is_in_melee() return self.fighting end
    function u:is_deployed() return self.deployed end
    function u:number_of_men_alive() return self.alive end
    function u:army() return self.force end
    function u:disable_special_ability(k, off)
        assert(k == "ulu_captivating_dance")
        self.off, self.changes = off, self.changes + 1
    end
    return u
end

local function army(id, ...)
    local troops = list(...)
    local f = {units=function() return troops end, unique_id=function() return id end}
    function f:create_unit_controller()
        local c = {}
        function c:add_units(u, ...)
            assert(u.force == f and not self.unit and select("#", ...) == 0)
            self.unit = u
        end
        function c:take_control() self.controlled = true end
        function c:kill()
            assert(self.controlled and self.unit.off and self.unit.alive > 0)
            self.unit.alive = 0
        end
        return c
    end
    return f
end
local function side(...)
    local forces = list(...)
    return {armies=function() return forces end}
end
local ordinary, masque = unit(1, "wh_dlc05_wef_inf_wardancers_0"), unit(2, "ulu_wef_inf_last_masque")
local home, away = army(4, ordinary), army(6, masque)
local sides = list(side(home), side(away))
bm = {now=0}
function bm:time_elapsed_ms() return self.now end
function bm:alliances() return sides end
function bm:register_phase_change_callback(phase, callback)
    assert(phase == "Deployed")
    self.start = callback
end
function bm:repeat_callback(callback, interval, name)
    assert(0 < interval and interval <= 200 and name == "ulu_loec_contact")
    self.poll = callback
end
assert(loadstring(io.read("*a"), "@ulu_encore.lua"))()
bm.start()
bm.poll()
local s, other = unit(3), unit(4)
table.insert(home:units(), s)
bm.poll()
assert(s.off and s.changes == 1)
s.fighting, other.deployed, other.fighting = true, false, true
table.insert(sides:item(2):armies(), army(8, other))
bm.poll()
assert(not s.off and other.off)
other.deployed = true
table.insert(home:units(), unit(5, "unrelated_reinforcement"))
bm.poll()
assert(s.changes == 2 and not other.off)
s.fighting = false
bm.poll()
assert(s.off and not other.off)
s.fighting = true
bm.poll()
assert(not s.off and s.changes == 4)
s.alive, other.alive = 0, 0
bm.poll()
s.fighting, other.fighting = false, false
bm.poll()
assert(s.changes == 4 and other.changes == 2)
assert(ordinary.changes == 0 and masque.changes == 0)
print("PASS  Encore tracks summons, reinforcements, melee, disengagement and death on either side")

-- A casualty and a summon can leave the army count unchanged. A second
-- summon's clock must start when it deploys, even in a much later battle.
local melee, late = unit(6), unit(7)
melee.force, late.force = home, away
home:units()[#home:units()] = melee
melee.fighting, late.deployed, late.fighting = true, false, true
table.insert(away:units(), late)
bm.now = 450700
bm.poll()
assert(melee.off == false and late.off)
bm.now, late.deployed = 480700, true
bm.poll()
assert(not late.off)
bm.now = 510699
bm.poll()
assert(not melee.off and melee.alive == 100 and late.alive == 100)
-- In the Altdorf siege, eleven models survived the game's unbinding damage.
bm.now, melee.alive = 510700, 11
bm.poll()
assert(melee.off and melee.alive == 0 and not late.off)
bm.now = 510900
bm.poll()
assert(melee.alive == 0 and late.alive == 100 and not late.off)
bm.now = 540700
bm.poll()
assert(late.alive == 0 and late.off)
assert(ordinary.alive == 100 and masque.alive == 100)
print("PASS  Each summon expires 60 seconds after deployment, including survivors in melee")
