#define NOMINMAX
#define IXR_WINDOWS
#include <windows.h>
#include <cstdlib>
// Unused engine file-wrapper functions: deliberately abort if invoked.
// This harness parses a genuine file via std::ifstream only.
namespace Platform {
inline HANDLE CreateFile(const char*, bool) { std::abort(); }
inline size_t GetFileSize(HANDLE) { std::abort(); }
inline bool ReadFile(HANDLE, void*, size_t) { std::abort(); }
}
#include "DDSTextureLoader9.h"
#include <filesystem>
#include <fstream>
#include <vector>
#include <iterator>
#include <cstdio>
#include <stdexcept>
#include <cstring>
#include "helper.inc"
using V=std::vector<unsigned char>;
V read(const wchar_t* p){std::ifstream f(std::filesystem::path(p),std::ios::binary);return V(std::istreambuf_iterator<char>(f),{});}
void req(bool b,const char*m){if(!b)throw std::runtime_error(m);}
V lock(IDirect3DTexture9*t){D3DLOCKED_RECT l{};req(SUCCEEDED(t->LockRect(0,&l,nullptr,D3DLOCK_READONLY)),"lock after module unload");V b(3840);for(int y=0;y<3;y++)memcpy(b.data()+1280*y,(unsigned char*)l.pBits+y*l.Pitch,1280);req(SUCCEEDED(t->UnlockRect(0)),"unlock");return b;}
int wmain(int argc,wchar_t**argv){try{req(argc==3,"input and expected runtime DDS required");auto data=read(argv[1]);auto expected=read(argv[2]);req(data.size()==3968&&expected.size()==3968,"size");
DDS_HEADER h{};memcpy(&h,data.data()+4,sizeof(h));
req(SafeProgressD3DXInput("ui\\safe_progress",h,data.size(),3840)&&SafeProgressD3DXInput("UI/SAFE_PROGRESS",h,data.size(),3840),"names gated");
req(!SafeProgressD3DXInput("ui\\other",h,data.size(),3840)&&!SafeProgressD3DXInput("ui\\safe_progress.dds",h,data.size(),3840)&&!SafeProgressD3DXInput(nullptr,h,data.size(),3840),"unrelated rejected");
req(!SafeProgressD3DXInput("ui\\safe_progress",h,3967,3839)&&!SafeProgressD3DXInput("ui\\safe_progress",h,3969,3841),"trailing truncated rejected");
auto wrong=h;wrong.height=12;req(!SafeProgressD3DXInput("ui\\safe_progress",wrong,3968,3840),"aligned rejected");wrong=h;wrong.mipMapCount=2;req(!SafeProgressD3DXInput("ui\\safe_progress",wrong,3968,3840),"mips rejected");wrong=h;wrong.ddspf.fourCC=D3DFMT_DXT1;req(!SafeProgressD3DXInput("ui\\safe_progress",wrong,3968,3840),"format rejected");wrong=h;wrong.caps2=512;req(!SafeProgressD3DXInput("ui\\safe_progress",wrong,3968,3840),"cube rejected");
HWND win=CreateWindowExW(0,L"STATIC",L"OP22 hidden NULLREF proof",WS_OVERLAPPEDWINDOW,0,0,64,64,nullptr,nullptr,GetModuleHandleW(nullptr),nullptr);req(win!=nullptr,"window");auto d3d=Direct3DCreate9(D3D_SDK_VERSION);req(d3d!=nullptr,"d3d9");D3DPRESENT_PARAMETERS pp{};pp.Windowed=TRUE;pp.SwapEffect=D3DSWAPEFFECT_DISCARD;pp.hDeviceWindow=win;pp.BackBufferWidth=64;pp.BackBufferHeight=64;pp.BackBufferFormat=D3DFMT_UNKNOWN;pp.BackBufferCount=1;IDirect3DDevice9*d=nullptr;req(SUCCEEDED(d3d->CreateDevice(D3DADAPTER_DEFAULT,D3DDEVTYPE_NULLREF,win,D3DCREATE_SOFTWARE_VERTEXPROCESSING,&pp,&d)),"NULLREF");
IDirect3DTexture9*t=nullptr;auto hr=LoadSafeProgressD3DX(d,data.data(),(UINT)data.size(),&t);printf("actual helper HR=%08X, module loaded after return=%d\n",(unsigned)hr,GetModuleHandleW(L"d3dx9_43.dll")!=nullptr);req(SUCCEEDED(hr)&&t,"helper success");req(lock(t)==V(expected.begin()+128,expected.end()),"exact reference BC3 post-unload");
D3DSURFACE_DESC desc{};req(SUCCEEDED(t->GetLevelDesc(0,&desc))&&desc.Width==320&&desc.Height==12&&desc.Format==D3DFMT_DXT5&&desc.Pool==D3DPOOL_SYSTEMMEM&&t->GetLevelCount()==1,"desc");
IDirect3DTexture9*dest=nullptr;req(SUCCEEDED(d->CreateTexture(320,12,1,0,D3DFMT_DXT5,D3DPOOL_DEFAULT,&dest,nullptr)),"normal default create");IDirect3DSurface9*a=nullptr,*b=nullptr;req(SUCCEEDED(t->GetSurfaceLevel(0,&a))&&SUCCEEDED(dest->GetSurfaceLevel(0,&b)),"normal levels");req(SUCCEEDED(d->UpdateSurface(a,nullptr,b,nullptr)),"normal production UpdateSurface");a->Release();b->Release();dest->Release();t->Release();d->Release();d3d->Release();DestroyWindow(win);puts("PASS exact helper gates, dynamic module lifetime, reference payload, standard DEFAULT UpdateSurface");return 0;}catch(std::exception&e){printf("FAIL %s\n",e.what());return 1;}}

