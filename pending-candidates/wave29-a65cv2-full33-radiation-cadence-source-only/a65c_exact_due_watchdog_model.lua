local ticks,calls={},{}
local amk={oau_watchdog=0,oau_reason=""}
local op22_a37_radiation={tick=function(a) assert(amk.oau_watchdog==0);ticks[#ticks+1]=a.time end}
local function drive(self)
	local op22_a37_due = false
	if self.timer250 < self.time then
		self.timer250=self.time+250
		amk.oau_watchdog=188
		self:update250(delta)
		op22_a37_due = true
	end
	amk.oau_watchdog = 0
	amk.oau_reason=""
	if op22_a37_due then
		assert(amk.oau_watchdog == 0,"A65C fixture original watchdog not clear")
		op22_a37_radiation.tick(self.object)
	end
end
local actor={timer250=-1}
actor.object=actor
function actor:update250(delta) assert(amk.oau_watchdog==188);calls[#calls+1]=self.time end
for _,t in ipairs({0,1,100,250,251,300,501,502,600,753})do actor.time=t;drive(actor)end
assert(#calls==#ticks and #ticks==4)
for i,t in ipairs({0,251,502,753})do assert(ticks[i]==t and calls[i]==t)end
assert(amk.oau_watchdog==0 and amk.oau_reason=="")
-- If unchanged original update250 raises, due must not be set/called.
function actor:update250(delta) error("test original update failed")end
actor.time=1100;local ok=pcall(drive,actor);assert(not ok and #ticks==4)
assert(amk.oau_watchdog==188) -- original failure state deliberately NOT reset by fixture, no forced bypass
print("A65C_EXACT_250MS_DUE_OUTSIDE_WATCHDOG_MODEL_PASS")
