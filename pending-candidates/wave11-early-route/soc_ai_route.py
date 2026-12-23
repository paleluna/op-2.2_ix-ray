"""Read-only SoC v8 AI map route proof; never drives game or modifies input map.
Native sources: xrGame/level_graph.cpp SoCNodeCompressed; xrEngine/xrLevel.h hdrNODES/NodePosition; xrGame/level_graph_inline.h.
"""
from pathlib import Path
import argparse,hashlib,heapq,json,math,struct,time
HEADER=56;NODE=21;MASK=(1<<23)-1
class Graph:
 def __init__(self,path):
  self.raw=path.read_bytes();self.sha=hashlib.sha256(self.raw).hexdigest();v,n,cell,fy,*box=struct.unpack_from('<II8f',self.raw);assert v==8 and len(self.raw)==HEADER+n*NODE and cell>0 and fy>0,(v,n,len(self.raw));self.count=n;self.cell=cell;self.fy=fy;self.lo=tuple(box[:3]);self.hi=tuple(box[3:]);self.row=math.floor((self.hi[2]-self.lo[2])/cell+1.5+0.0001);self.cols=math.floor((self.hi[0]-self.lo[0])/cell+1.5+0.0001);self.path=path
 def pos(self,i):
  assert 0<=i<self.count;off=HEADER+i*NODE+16;xz=struct.unpack_from('<I',self.raw,off)[0]&0xffffff;y=struct.unpack_from('<H',self.raw,off+3)[0];return self.lo[0]+self.cell*(xz//self.row),self.lo[1]+self.fy*y/65535,self.lo[2]+self.cell*(xz%self.row)
 def neighbors(self,i):
  off=HEADER+i*NODE
  for d,shift in ((0,0),(2,7),(5,6),(8,5)):
   j=(struct.unpack_from('<I',self.raw,off+d)[0]>>shift)&MASK
   if j<self.count:yield j
 def nearest(self,p):
  # Native coords and directed links decoded from exact v8 format. Nearest by 3d distance, guide only.
  best=min(range(self.count),key=lambda i:math.dist(self.pos(i),p));return best,self.pos(best),math.dist(self.pos(best),p)
 def route(self,start,end):
  target=self.pos(end);q=[(math.dist(self.pos(start),target),0,start)];g={start:0};prev={};p_cache={};seen=set()
  def pos(i):
   if i not in p_cache:p_cache[i]=self.pos(i)
   return p_cache[i]
  while q:
   _,cost,i=heapq.heappop(q)
   if i in seen:continue
   if i==end:
    route=[i]
    while i!=start:i=prev[i];route.append(i)
    route.reverse();return route,cost,len(seen)
   seen.add(i);ip=pos(i)
   for j in self.neighbors(i):
    if j in seen:continue
    jp=pos(j);d=math.dist(ip,jp)
    if d>4*self.cell:continue # honest guard against unexpected invalid compressed link
    nc=cost+d
    if nc<g.get(j,math.inf):g[j]=nc;prev[j]=i;heapq.heappush(q,(nc+math.dist(jp,target),nc,j))
  raise ValueError(f'no directed AI map route {start}->{end} visited={len(seen)}')
 def coarse(self,route,interval=10):
  # No assertion that straight segments are collision free: exact chain preserved to validate short hops.
  out=[route[0]];total=0
  for a,b in zip(route,route[1:]):
   total+=math.dist(self.pos(a),self.pos(b))
   if total>=interval:out.append(b);total=0
  if out[-1]!=route[-1]:out.append(route[-1])
  return [{'id':i,'pos':[round(x,4) for x in self.pos(i)]} for i in out]

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--level-ai',type=Path,required=True);p.add_argument('--start',nargs=3,type=float,required=True);p.add_argument('--goal',nargs=3,type=float,required=True);p.add_argument('--output',type=Path);a=p.parse_args();g=Graph(a.level_ai);s,sp,sd=g.nearest(a.start);e,ep,ed=g.nearest(a.goal);route,length,visited=g.route(s,e)
 assert all(b in tuple(g.neighbors(a)) for a,b in zip(route,route[1:]));assert len(route)==len(set(route));out={'status':'PASS offline directed SoC AI map route; no gameplay or open path guarantee','sha256':g.sha,'format_version':8,'vertex_count':g.count,'cell_size':g.cell,'row_length':g.row,'box_min':g.lo,'box_max':g.hi,'start':{'source':a.start,'id':s,'pos':sp,'distance':sd},'goal':{'source':a.goal,'id':e,'pos':ep,'distance':ed},'path_vertices':len(route),'path_length_m':round(length,3),'expanded':visited,'coarse_guides':g.coarse(route),'full_path_node_ids':route,'full_path_points':[[round(x,4) for x in g.pos(i)] for i in route]}
 print(json.dumps({k:v for k,v in out.items() if not k.startswith('full_path') and k!='coarse_guides'},indent=2));
 if a.output:
  with a.output.open('x',encoding='utf-8') as f:json.dump(out,f,indent=2)
if __name__=='__main__':main()
