#include <cassert>
#include <cstring>
#include <cstdio>
#include <string>
#include <iostream>
using TStatus=char[256];
#define EQ(a,b) (std::strcmp(a,b)==0)
#define xr_strcat(a,b) strcat_s(a,b)
#define xr_strcpy(a,b) strcpy_s(a,b)
struct IConsole_Command {virtual ~IConsole_Command()=default;virtual void Status(TStatus&)=0;bool invalid=false;void InvalidSyntax(){invalid=true;} std::string Save(){TStatus s{};Status(s);return s;}};
class CCC_Boolean: public IConsole_Command {
public: bool* value;
CCC_Boolean(const char*,bool*state):value(state){}
	bool GetValue() const
	{
		return *value;
	}
	
	void SetValue(bool new_value)
	{
		*value = new_value;
	}
	
	virtual void	Execute	(const char* args)
	{
		if (EQ(args, "on") || EQ(args, "true") || EQ(args, "1"))
		{
			*value = true;
		}
		else if (EQ(args, "off") || EQ(args, "false") || EQ(args, "0"))
		{
			*value = false;
		}
		else
		{
			InvalidSyntax();
		}
	}

	virtual void Status(TStatus& S)
	{
		S[0] = 0;
		*value ? xr_strcat(S, "true") : xr_strcat(S, "false");
	}

};
// Original options getter accepts only "on"/"1", unlike modern Boolean
// Status "true"/"false". Scope the original token spelling to this actual alias.
class CCC_Op22HudArtPanel final : public CCC_Boolean
{
public:
    CCC_Op22HudArtPanel(const char* name, bool* state) : CCC_Boolean(name,state) {}
    void Status(TStatus& S) override
    {
        xr_strcpy(S, GetValue() ? "on" : "off");
    }
};

bool original_getter(const std::string&s){return s=="on"||s=="1";}
int main(){
 bool state=false;CCC_Boolean originalGeneric("g_artefacts_on_hud",&state);CCC_Op22HudArtPanel alias("hud_art_panel_visible",&state);
 alias.Execute("on");assert(state&&alias.Save()=="on"&&originalGeneric.Save()=="true"&&original_getter(alias.Save())&&!original_getter(originalGeneric.Save()));
 alias.Execute("off");assert(!state&&alias.Save()=="off"&&!original_getter(alias.Save())&&originalGeneric.Save()=="false");
 alias.Execute("1");assert(state&&alias.Save()=="on");alias.Execute("0");assert(!state&&alias.Save()=="off");
 alias.Execute("true");assert(state&&alias.Save()=="on");alias.Execute("false");assert(!state&&alias.Save()=="off");
 alias.Execute("on");alias.Execute("bad");assert(state&&alias.invalid&&alias.Save()=="on");
 originalGeneric.Execute("off");assert(alias.Save()=="off");alias.Execute("on");assert(originalGeneric.Save()=="true");
 std::cout<<"PASS actual extracted native Boolean Execute/Status, scoped alias on/off, original getter and shared persistence controls\n";
}
