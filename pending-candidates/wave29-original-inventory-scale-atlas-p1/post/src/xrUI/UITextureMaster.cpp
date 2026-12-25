// file:		UITextureMaster.h
// description:	holds info about shared textures. able to initialize external controls
//				through IUITextureControl interface
// created:		11.05.2005
// author:		Serge Vynnychenko
// mail:		narrator@gsc-game.kiev.ua
//
// copyright 2005 GSC Game World


#include "stdafx.h"
#include "UITextureMaster.h"
#include "UIVectorBinding.h"
#include "Widgets/UIStaticItem.h"
#include "uiabstract.h"
#include "xrUIXmlParser.h"
#include "Op22UIProfiles.h"
#include "../xrCore/Op22ProfileTexturePath.h"

xr_map<shared_str, TEX_INFO>	CUITextureMaster::m_textures;
xr_map<sh_pair, ui_shader>		CUITextureMaster::m_shaders;

namespace
{
    xr_map<shared_str, TEX_INFO> s_op22AtlasBackup;
    xr_vector<shared_str> s_op22AtlasAdded;
}
void CUITextureMaster::FreeTexInfo()
{
    s_op22AtlasBackup.clear();
    s_op22AtlasAdded.clear();
	m_textures.clear	();
	FreeCachedShaders	();
}

void CUITextureMaster::FreeCachedShaders()
{
	m_shaders.clear();
}

void CUITextureMaster::ParseShTexInfoLegacy(const char* xml_file)
{
	CUIXml xml;
	xml.Load(CONFIG_PATH, UI_PATH, xml_file);
	shared_str file = xml.Read("file_name",0,""); 

//	shared_textures_it	sht_it = m_shTex.find(texture);
//	if (m_shTex.end() == sht_it)
//	{
		int num = xml.GetNodesNum("",0,"texture");
//		regions regs;
		for (int i = 0; i<num; i++)
		{
			TEX_INFO info;

			info.file = file;

			info.rect.x1 = xml.ReadAttribFlt("texture",i,"x");
			info.rect.x2 = xml.ReadAttribFlt("texture",i,"width") + info.rect.x1;
			info.rect.y1 = xml.ReadAttribFlt("texture",i,"y");
			info.rect.y2 = xml.ReadAttribFlt("texture",i,"height") + info.rect.y1;
			shared_str id = xml.ReadAttrib("texture",i,"id");

			m_textures.insert(std::make_pair(id,info));
		}
//		m_shTex.insert(std::make_pair(texture, regs));
//	}
}
bool CUITextureMaster::ApplyOp22HudAtlas(const Op22UIProfile& p)
{
    CUIXml xml;
    xr_string directory = xr_string("ui\\") + Op22HudProfiles().XmlPath(p, "");
    directory.pop_back(); // XmlPath appends the final separator; public Load supplies it.
    if (!xml.Load(CONFIG_PATH, directory.c_str(), "ui_hud.xml")) return false;
    const auto texture = Op22HudProfiles().TextureFor(p, xml.Read("file_name", 0, ""));
    if (!texture.size()) return false;
    xr_map<shared_str, TEX_INFO> next;
    const int count = xml.GetNodesNum("", 0, "texture");
    if (count <= 0 || count > 4096) return false;
    for (int i = 0; i < count; ++i)
    {
        TEX_INFO t;
        t.file = texture;
        t.rect.x1 = xml.ReadAttribFlt("texture",i,"x");
        t.rect.y1 = xml.ReadAttribFlt("texture",i,"y");
        t.rect.x2 = t.rect.x1 + xml.ReadAttribFlt("texture",i,"width");
        t.rect.y2 = t.rect.y1 + xml.ReadAttribFlt("texture",i,"height");
        shared_str id = xml.ReadAttrib("texture",i,"id");
        if (!id.size() || !std::isfinite(t.rect.x1) || !std::isfinite(t.rect.y1) ||
            !std::isfinite(t.rect.x2) || !std::isfinite(t.rect.y2) ||
            t.rect.x1 < 0.f || t.rect.y1 < 0.f || t.rect.width() <= 0.f || t.rect.height() <= 0.f ||
            !next.emplace(id,t).second) return false;
    }
    // Restore only the prior overlay, then install the fully parsed next one.
    for (auto& id : s_op22AtlasAdded) m_textures.erase(id);
    for (auto& entry : s_op22AtlasBackup) m_textures.insert_or_assign(entry.first, entry.second);
    s_op22AtlasBackup.clear(); s_op22AtlasAdded.clear();
    for (auto& entry : next)
    {
        if (const auto old = m_textures.find(entry.first); old != m_textures.end())
            s_op22AtlasBackup.emplace(old->first, old->second);
        else s_op22AtlasAdded.push_back(entry.first);
        m_textures.insert_or_assign(entry.first, entry.second);
    }
    return true;
}
bool CUITextureMaster::ApplyOp22InventoryScaleAtlas()
{
    if (!LegacyUIProfilesEnabled() || !Op22InventoryProfiles().Enabled() || !pSettings ||
        !pSettings->line_exist("op22_compatibility","legacy_ui_profile_scale_atlas")) return true;
    const char* gate = pSettings->r_string("op22_compatibility","legacy_ui_profile_scale_atlas");
    if (!gate || xr_strcmp(gate,"true") != 0) return true;
    // Original common (not per-skin) inventory atlas. These nine regions
    // are absent from the current base registry; never replace the whole atlas.
    CUIXml xml;
    if (!xml.Load(CONFIG_PATH,"ui\\op22_profiles\\inventory","op22_scale_atlas.xml")) return false;
    const shared_str file = xml.Read("file_name",0,"");
    if (!file.size() || xr_strcmp(file.c_str(),"ui\\ui_inventory2") != 0) return false;
    string_path dds;
    if (!FS.exist(dds,_game_textures_,file.c_str(),".dds")) return false;
    struct Region { const char* id; int x,y,w,h; };
    static constexpr Region authored[] = {
        {"ui_scale_red_2",1035,965,197,14},
        {"ui_scale_green_2",1035,986,197,14},
        {"ui_scale_yellow_2",1035,1007,197,14},
        {"ui_scale_red_3",1119,697,14,197},
        {"ui_scale_green_3",1140,697,14,197},
        {"ui_scale_yellow_3",1161,697,14,197},
        {"ui_scale_red_21",1035,902,189,13},
        {"ui_scale_green_21",1035,923,189,13},
        {"ui_scale_yellow_21",1035,944,189,13},
    };
    const int count=xml.GetNodesNum("",0,"texture");
    if (count != int(std::size(authored))) return false;
    xr_map<shared_str,TEX_INFO> next;
    for (int i=0;i<count;++i)
    {
        const shared_str id = xml.ReadAttrib("texture",i,"id","");
        if (!id.size()) return false;
        const auto* region=std::find_if(std::begin(authored),std::end(authored),
            [&](const Region& r){ return xr_strcmp(id.c_str(),r.id)==0; });
        if (region==std::end(authored)) return false;
        if (xml.ReadAttribFlt("texture",i,"x",-1.f)!=region->x ||
            xml.ReadAttribFlt("texture",i,"y",-1.f)!=region->y ||
            xml.ReadAttribFlt("texture",i,"width",-1.f)!=region->w ||
            xml.ReadAttribFlt("texture",i,"height",-1.f)!=region->h) return false;
        TEX_INFO t;
        t.file=file;
        t.rect.set(float(region->x),float(region->y),float(region->x+region->w),float(region->y+region->h));
        if (!next.emplace(id,t).second) return false;
        // Fail closed on a conflicting pre-existing region. Exact existing
        // registrations are idempotent, unrelated IDs never touched.
        if (const auto old=m_textures.find(id); old!=m_textures.end())
        {
            const auto& a=old->second;
            if (a.file!=t.file || a.rect.x1!=t.rect.x1 || a.rect.y1!=t.rect.y1 ||
                a.rect.x2!=t.rect.x2 || a.rect.y2!=t.rect.y2) return false;
        }
    }
    for (auto& entry : next) m_textures.emplace(entry.first,entry.second);
    return true;
}
void CUITextureMaster::ParseShTexInfo(const char* xml_file)
{
	CUIXml						xml;
	xml.Load					(CONFIG_PATH, "ui\\textures_descr", xml_file);

	int files_num				= xml.GetNodesNum("",0,"file");


	for(int fi=0; fi<files_num; ++fi)
	{
		XML_NODE* root_node			= xml.GetLocalRoot();
		shared_str file				= xml.ReadAttrib("file", fi, "name"); 
		float fileScale				= xml.ReadAttribFlt("file", fi, "scale", 1.f); 

		XML_NODE* node				= xml.NavigateToNode("file", fi);

		int num						= xml.GetNodesNum(node, "texture");
		for (int i = 0; i<num; i++)
		{
			TEX_INFO info;

			info.file = file;

			info.rect.x1 = xml.ReadAttribFlt(node, "texture",i,"x") * fileScale;
			info.rect.x2 = xml.ReadAttribFlt(node, "texture",i,"width") * fileScale + info.rect.x1;
			info.rect.y1 = xml.ReadAttribFlt(node, "texture",i,"y") * fileScale;
			info.rect.y2 = xml.ReadAttribFlt(node, "texture",i,"height") * fileScale + info.rect.y1;
			shared_str id = xml.ReadAttrib	(node, "texture",i,"id");
			m_textures.insert(std::make_pair(id,info));
		}

		xml.SetLocalRoot		(root_node);
	}
}

bool CUITextureMaster::IsSh(const shared_str& texture_name){
	return strstr(texture_name.c_str(),"\\") ? false : true;
}

bool CUITextureMaster::InitTexture(const shared_str& texture_name, const shared_str& shader_name, ui_shader& out_shader, Frect& out_rect, bool warn_about_missing_tex)
{
	// Step 1 - try to read texture from XML
	xr_map<shared_str, TEX_INFO>::iterator it	= m_textures.find(texture_name);
	if (it != m_textures.end())
	{
		out_shader			= CreateTextureShader(it->second.file, shader_name);
		out_rect			= (*it).second.rect;
		return true;
	}
	// Step 2 - if texture is not in XML, try to load existing file
	string_path tmp;
    const auto resolved = Op22ResolveProfileTexture(texture_name);
    bool texExist = Op22ProfileTexture::Resolve(tmp, resolved.c_str()) || FS.exist(tmp, _game_textures_, resolved.c_str());
	if (texExist || warn_about_missing_tex)
	{
		out_shader = CreateTextureShader(resolved, shader_name);
	}
	else
	{
		out_shader = CreateTextureShader("ed\\ed_not_existing_texture", shader_name);
	}
	return false;
}

bool CUITextureMaster::InitTexture(const shared_str& texture_name, CUIStaticItem* tc, const shared_str& shader_name, bool warn_about_missing_tex)
{
	// Step 1 - try to read texture from XML
	xr_map<shared_str, TEX_INFO>::iterator it = m_textures.find(texture_name);
	if (it != m_textures.end())
	{
		tc->SetShader(CreateTextureShader(it->second.file, shader_name));
		tc->SetTextureRect((*it).second.rect);
		tc->SetSize(Fvector2().set(it->second.rect.width(), it->second.rect.height()));
		return true;
	}
	// Step 2 - if texture is not in XML, try to load existing file
	string_path tmp;
    const auto resolved = Op22ResolveProfileTexture(texture_name);
    bool texExist = Op22ProfileTexture::Resolve(tmp, resolved.c_str()) || FS.exist(tmp, _game_textures_, resolved.c_str());
	if (texExist || warn_about_missing_tex)
	{
		tc->SetShader(CreateTextureShader(resolved, shader_name));
	}
	else
	{
		tc->SetShader(CreateTextureShader("ed\\ed_not_existing_texture", shader_name));
	}

	return false;
}

bool CUITextureMaster::InitTexture(const shared_str& svg_texture_name, CUIStaticItem* tc, float fWidgetWidth, float fWidgetHeight, SVGTintRGBA svgTint)
{
	if (tc == nullptr)
		return false;
	return CUIVectorBinding::ApplyVectorFileToStaticItem(svg_texture_name, svgTint, *tc, fWidgetWidth, fWidgetHeight);
}

bool CUITextureMaster::IsVectorName(const char* Name)
{
	const size_t Length = Name ? xr_strlen(Name) : 0;
	return Length > 4 && !_stricmp(Name + Length - 4, ".svg");
}

bool CUITextureMaster::InitSizedTexture(const shared_str& Name, CUIStaticItem* Item, float Width, float Height)
{
	if (!Name.size())
	{
		return false;
	}
	if (IsVectorName(Name.c_str()))
	{
		return InitTexture(Name, Item, Width, Height);
	}
	return InitTexture(Name, Item);
}

Frect CUITextureMaster::GetTextureRect(const shared_str&  texture_name){
	TEX_INFO info = FindItem(texture_name);
	return info.rect;
}

const char* CUITextureMaster::GetTextureFileName(const char* texture_name) {
	xr_map<shared_str, TEX_INFO>::iterator	it;
	it = m_textures.find(texture_name);

	if (it != m_textures.end())
		return *((*it).second.file);
	R_ASSERT3(false, "CUITextureMaster::GetTextureFileName Can't find texture", texture_name);
	return 0;
}

float CUITextureMaster::GetTextureHeight(const shared_str&  texture_name){
	TEX_INFO info = FindItem(texture_name);
	return info.rect.height();
}

float CUITextureMaster::GetTextureWidth(const shared_str&  texture_name)
{
	TEX_INFO info = FindItem(texture_name);
	return info.rect.width();
}

TEX_INFO CUITextureMaster::FindItem(const shared_str&  texture_name)
{
	xr_map<shared_str, TEX_INFO>::iterator	it;
	it = m_textures.find(texture_name);

	if (it != m_textures.end())
		return (it->second);
	else{
		return TEX_INFO();
	}
}

bool CUITextureMaster::ItemExist(const shared_str& texture_name)
{
	const auto it = m_textures.find(texture_name);
	if (it != m_textures.end())
	{
		return true;
	};
	string_path tmp;
    const auto resolved = Op22ResolveProfileTexture(texture_name);
    return Op22ProfileTexture::Resolve(tmp, resolved.c_str()) || FS.exist(tmp, _game_textures_, resolved.c_str());
}

void CUITextureMaster::GetTextureShader(const shared_str&  texture_name, ui_shader& sh){
	xr_map<shared_str, TEX_INFO>::iterator	it;
	it = m_textures.find(texture_name);

	R_ASSERT3(it != m_textures.end(), "can't find texture", texture_name.c_str());

	sh->create("hud\\default", *((*it).second.file));	
}

ui_shader CUITextureMaster::CreateTextureShader(const shared_str& texture_name, const shared_str& shader_name)
{
	sh_pair p = {texture_name, shader_name};
	xr_map<sh_pair, ui_shader>::iterator sh_it = m_shaders.find(p);
	if (sh_it == m_shaders.end())
	{
		m_shaders[p]->create(shader_name.c_str(), texture_name.c_str());
	}
	return m_shaders[p];
}
