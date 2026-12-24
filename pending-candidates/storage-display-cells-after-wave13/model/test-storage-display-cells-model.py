#!/usr/bin/env python3
"""Extract exact synthetic display extension; compile with minimal graphics/INI mock and original marker XML values."""
from pathlib import Path
import argparse,hashlib,json,xml.etree.ElementTree as ET
p=argparse.ArgumentParser();p.add_argument('--candidate',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();m=json.loads((a.candidate/'NATIVE_STORAGE_DISPLAY_CELLS.json').read_text());rel=m['files'][0]['file'];b=(a.candidate/'candidate'/rel).read_bytes();assert hashlib.sha256(b).hexdigest()==m['files'][0]['after_sha256'];s=b.decode('latin1').replace('\r\n','\n');body=s[s.index('// Display-only synthetic storage cells.'):s.index('CUICellItem* CreateSectionCell')]
xml=(a.game_root/'gamedata/configs/ui/cell_item.xml').read_bytes();root=ET.fromstring(xml);mark=root.find('ci_exo_charge');assert mark is not None and mark.findtext('texture')=='charged';params={k:mark.attrib[k] for k in ('position','indent','width','height')};texture=a.game_root/'gamedata/textures/charged.dds';assert texture.is_file() and texture.stat().st_size>128
base=r'''
#ifdef NDEBUG
#undef NDEBUG
#endif
#include <cassert>
#include <cstdio>
#include <cstring>
#include <cmath>
#include <string>
#include <map>
#include <vector>
#include <algorithm>
#include <set>
using u32=unsigned;
#define INV_GRID_WIDTH(x) (50.f*(x))
#define INV_GRID_HEIGHT(x) (50.f*(x))
#define CONFIG_PATH "configs"
#define UI_PATH "ui"
int xr_strcmp(const char*a,const char*b){return std::strcmp(a,b);}void Msg(const char*,...){}
template<class T>void xr_delete(T*&x){delete x;x=nullptr;}
struct Fvector2{float x=0,y=0;Fvector2&set(float a,float b){x=a;y=b;return *this;}void mul(Fvector2 o){x*=o.x;y*=o.y;}void add(Fvector2 a,Fvector2 b){x=a.x+b.x;y=a.y+b.y;}};
struct Frect{Fvector2 lt,rb;};struct Ivector2{int x=2,y=1;};
struct shared_str{std::string value;shared_str& operator=(const char*p){value=p?p:"";return *this;}size_t size()const{return value.size();}};
struct CUIWindow{static std::set<const CUIWindow*> live;CUIWindow(){live.insert(this);}virtual~CUIWindow(){live.erase(this);}static bool IsAliveWindow(const CUIWindow*w){return live.count(w)>0;}};std::set<const CUIWindow*>CUIWindow::live;
int children_destroyed=0;
struct CUIStatic:CUIWindow{bool autod=false,shown=true,heading=false,stretch=false,texture=false;float angle=0;u32 color=0xffffffff;Fvector2 size{100,50},pos;Frect rect;int shader=0;std::vector<CUIStatic*>children;
 virtual~CUIStatic(){for(auto*p:children){if(p->autod)delete p;}++children_destroyed;}void SetAutoDelete(bool x){autod=x;}void SetShader(int x){shader=x;}void TextureOn(){texture=true;}virtual void SetTextureColor(u32 c){color=c;}virtual u32 GetTextureColor() const{return color;}
 void AttachChild(CUIStatic*w){assert(w&&std::find(children.begin(),children.end(),w)==children.end());children.push_back(w);}void DetachChild(CUIStatic*w){auto i=std::find(children.begin(),children.end(),w);assert(i!=children.end());children.erase(i);if(w->autod)delete w;}
 void SetWndSize(Fvector2 s){size=s;}Fvector2 GetWndSize(){return size;}float GetWidth(){return size.x;}float GetHeight(){return size.y;}void SetWndPos(Fvector2 p){pos=p;}void SetTextureRect(Frect r){rect=r;}void SetStretchTexture(bool q){stretch=q;}void EnableHeading(bool q){heading=q;}bool Heading(){return heading;}void SetHeading(float a){angle=a;}float GetHeading(){return angle;}void SetHeadingPivot(Fvector2,Fvector2,bool){}void ResetHeadingPivot(){}void Show(bool q){shown=q;}bool IsShown(){return shown;}
};
struct CUICellItem:CUIStatic{void*m_pData=nullptr;Ivector2 m_grid_size{};virtual void Update(){};bool IsOwnerListValid(){return true;}};
struct CUIOp22SectionCell:CUICellItem{std::string section;float condition;CUIOp22SectionCell(const char*s,float v,bool):section(s),condition(v){};const char*Section(){return section.c_str();}void Update()override{}};
struct UIManager{float get_current_kx(){return 1.2f;}};UIManager UI(){return {};}
struct Settings{std::map<std::string,std::map<std::string,std::string>>values;bool section_exist(const char*s){return s&&values.count(s);}bool line_exist(const char*s,const char*k){return section_exist(s)&&values[s].count(k);}const char*r_string(const char*s,const char*k){return values[s][k].c_str();}int r_s32(const char*s,const char*k){return std::stoi(values[s][k]);}};
Settings settings,*pSettings=&settings;
namespace InventoryUtilities{struct InventoryIconParams{float scaleIcon=1.f,inv_grid_x=0,inv_grid_y=0,inv_grid_width=1,inv_grid_height=1;const char*icons_texture="test_sprite";};InventoryIconParams GetInventoryIconParams(const char*){return {};}int GetEquipmentIconsShader(const char*){return 17;}}
struct CUIXml{bool Load(const char*,const char*,const char*f){return !std::strcmp(f,"cell_item.xml");}bool NavigateToNode(const char*f,int){return !std::strcmp(f,"ci_exo_charge");}const char*ReadAttrib(const char*,int,const char*,const char*){return MARK_POSITION;}float ReadAttribFlt(const char*,int,const char*,float){return MARK_INDENT;}};
struct CUIXmlInit{static bool InitStatic(CUIXml&,const char*f,int,CUIStatic*w,bool){if(std::strcmp(f,"ci_exo_charge"))return false;w->SetWndSize(Fvector2().set(MARK_WIDTH,MARK_HEIGHT));w->TextureOn();return true;}};
'''.replace('MARK_POSITION','"'+params['position']+'"').replace('MARK_INDENT',params['indent']+'.f').replace('MARK_WIDTH',params['width']+'.f').replace('MARK_HEIGHT',params['height']+'.f')
tests=r'''
int main(){
 settings.values["display"]={{"scope_name","sprite_a"},{"scope_x","10"},{"scope_y","5"},{"silencer_name","sprite_b"},{"silencer_x","20"},{"silencer_y","10"},{"grenade_launcher_name","sprite_c"},{"grenade_launcher_x","30"},{"grenade_launcher_y","15"}};
 for(const char*s:{"sprite_a","sprite_b","sprite_c","battery_record","outfit_record"})settings.values[s]={};
 assert(!CreateWeaponSectionCondition("unknown",.5f)&&!CreateOutfitSectionCondition("unknown",.5f));
 {
  auto* base=CreateWeaponSectionCondition("display",.61f);assert(base&&base->m_pData==nullptr);auto*cell=ScriptWeaponSection(base);assert(cell&&!ScriptOutfitSection(base)&&cell->condition==.61f);
  AttachDisplayScope(cell);AttachDisplayScope(cell);assert(cell->children.size()==1);auto*first=cell->children[0];assert(first->texture&&first->shader==17&&first->pos.x==10.f&&first->pos.y==5.f&&first->size.x==50.f&&first->size.y==50.f);
  AttachDisplaySilencer(cell);AttachDisplayLauncher(cell);assert(cell->children.size()==3);auto*third=cell->children[2];cell->SetTextureColor(0xff00ff00);assert(first->color==0xff00ff00&&third->color==0xff00ff00);
  cell->SetWndSize({50,100});cell->EnableHeading(true);cell->SetHeading(1.5708f);cell->Update();assert(first->Heading()&&std::abs(first->pos.x-6.f)<.001f&&first->pos.y==40.f&&first->size.x==50.f&&first->size.y==50.f);
  int before=children_destroyed;DetachDisplaySilencer(cell);DetachDisplaySilencer(cell);assert(children_destroyed==before+1&&cell->children.size()==2&&CUIWindow::IsAliveWindow(first)&&CUIWindow::IsAliveWindow(third));
  DetachDisplayScope(cell);assert(cell->children.size()==1&&CUIWindow::IsAliveWindow(third));delete cell;assert(!CUIWindow::IsAliveWindow(third));
 }
 {
  auto*base=CreateOutfitSectionCondition("outfit_record",.4f);assert(base&&base->m_pData==nullptr);auto*cell=ScriptOutfitSection(base);assert(cell&&!ScriptWeaponSection(base)&&cell->condition==.4f&&cell->children.size()==1);auto*mark=cell->children[0];assert(!mark->IsShown()&&mark->size.x==15.f&&mark->size.y==25.f&&mark->texture);
  AttachDisplayScope(cell);assert(cell->children.size()==1&&!mark->IsShown());AttachDisplayAccum(cell,"battery_record",.37f);assert(mark->IsShown()&&mark->pos.x==3.f&&mark->pos.y==3.f);cell->Update();assert(mark->IsShown()&&cell->m_pData==nullptr);
  AttachDisplayAccum(cell,"battery_record",.81f);assert(cell->children.size()==1);DetachDisplayAccum(cell);cell->Update();assert(!mark->IsShown());DetachDisplayAccum(cell);delete cell;assert(!CUIWindow::IsAliveWindow(mark));
 }
 assert(CUIWindow::live.empty());std::puts("PASS exact synthetic storage display class model: real section factory type, no live inventory pointer, idempotent overlay attach/detach, configured sprite offsets and rotated layout, color propagation, original 15x25 left-top charge marker from actual XML, attach/detach/lifetime. MODEL ONLY.");
}
'''
a.output.mkdir(parents=True,exist_ok=False);(a.output/'main.cpp').write_text(base+body+tests,encoding='utf-8');(a.output/'CMakeLists.txt').write_text('cmake_minimum_required(VERSION 3.20)\nproject(op22_storage_display_model LANGUAGES CXX)\nadd_executable(op22_storage_display_model main.cpp)\nset_property(TARGET op22_storage_display_model PROPERTY CXX_STANDARD 17)\n',encoding='ascii');(a.output/'ORIGINAL_MARKER.json').write_text(json.dumps({'xml_sha256':hashlib.sha256(xml).hexdigest(),'original_marker':params,'texture':'charged.dds','texture_sha256':hashlib.sha256(texture.read_bytes()).hexdigest()},indent=2),encoding='ascii')
