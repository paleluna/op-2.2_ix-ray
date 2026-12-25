local function finite(x)return type(x)=="number" and x==x and math.abs(x)<math.huge end
-- Native condition update runs after this binder; restore uses prior accumulator and is pending until next native condition update.
local function cadence_model(samples,decay)
 if #samples<3 or #samples>512 or not finite(decay) or decay<0 then return nil,"sample_count_or_decay" end
 local states={}
 for ms=0,100 do states[#states+1]={acc=ms/1000,pending=0,r=samples[1].rad,pos=0,neg=0,err=0} end
 local eps=.00000005 -- float32 ambiguity at exact .10000000149 branch
 for i=1,#samples-1 do
  local s,n=samples[i],samples[i+1];local dt=s.dt
  if not finite(dt) or dt<0 or dt>1.5 or not finite(s.post) or not finite(s.rad) or not finite(n.rad) then return nil,"sample_values" end
  local nexts,keys={},{};local tol=.000002+i*.00000001
  for _,q in ipairs(states) do
   local r=math.max(0,math.min(1,q.r+q.pending-(q.r>0 and decay*dt or 0)))
   local err=math.abs(r-n.rad)
   if err<=tol then
    local pos=q.pos+(q.pending>0 and 1 or 0);local neg=q.neg+(q.pending<0 and 1 or 0)
    local function add(acc,pending)
     local key=string.format("%.8f|%.10f|%.10f|%d|%d",acc,pending,r,pos,neg)
     if not keys[key] then keys[key]=true;nexts[#nexts+1]={acc=acc,pending=pending,r=r,pos=pos,neg=neg,err=math.max(q.err,err)} end
    end
    if q.acc<.10000000149+eps then add(q.acc+dt,0) end
    if q.acc>=.10000000149-eps then add(0,q.acc*s.post) end
   end
  end
  if #nexts==0 or #nexts>512 then return nil,"no_bounded_native_cadence_fit_at_"..i end
  states=nexts
 end
 local result={fits=#states,min_pos=512,min_neg=512,max_err=0,tolerance=.000002+(#samples-1)*.00000001}
 for _,q in ipairs(states) do result.min_pos=math.min(result.min_pos,q.pos);result.min_neg=math.min(result.min_neg,q.neg);result.max_err=math.max(result.max_err,q.err) end
 return result
end

local function make(mode)
 local t={};local acc=0;local pending=0;local rad=0
 for i=1,151 do
  local dt=mode=="variable" and ({.05,.08,.17,.12,.19,.09})[(i-1)%6+1] or .16
  local source=i<=50 and 0 or i<=100 and .0035 or -.0025
  t[i]={dt=dt,rad=rad,post=source}
  rad=math.max(0,math.min(1,rad+pending-(rad>0 and .0001*dt or 0)))
  if acc<.10000000149 then acc=acc+dt;pending=0 else pending=acc*source;acc=0 end
 end
 return t
end
for _,mode in ipairs({"fixed","variable"}) do
 local t=make(mode);local f,w=cadence_model(t,.0001);assert(f,w);assert(f.min_pos>=2 and f.min_neg>=2 and f.max_err<=f.tolerance)
 local bad=make(mode);bad[85].rad=bad[85].rad+.001;assert(not cadence_model(bad,.0001))
end
local x=make("fixed");for i=1,#x do x[i].rad=0 end;assert(not cadence_model(x,.0001))
assert(not cadence_model({},.0001))
print("A65CV2_CADENCE_MODEL_PASS fixed variable wrong sample zero_effect short_model")
