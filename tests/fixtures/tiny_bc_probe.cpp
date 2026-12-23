#define NOMINMAX
#define IXR_WINDOWS
#include <Windows.h>
#include "TinyLegacyBC9.h"
#include <array>
#include <cstdio>
#include <filesystem>
#include <fstream>
#include <iterator>
#include <stdexcept>
#include <string>
#include <vector>

#ifdef OP22_COMPARE_D3DX
#include <d3dx9tex.h>
#endif

static void Require(bool ok, const char* message)
{
    if (!ok) throw std::runtime_error(message);
}

static void CheckHR(HRESULT hr, const char* message)
{
    if (FAILED(hr)) {
        std::printf("%s HRESULT=0x%08X\n", message, static_cast<unsigned>(hr));
        throw std::runtime_error(message);
    }
}

struct DeviceRelease { void operator()(IDirect3DDevice9* p) const noexcept { if (p) p->Release(); } };
struct D3DRelease { void operator()(IDirect3D9* p) const noexcept { if (p) p->Release(); } };
struct HiddenWindow { HWND hwnd; ~HiddenWindow() { if (hwnd) DestroyWindow(hwnd); } };

static void ProbeGpu(const DDS_HEADER& header, const uint8_t* bits, size_t count,
    const std::vector<uint8_t>& full_dds)
{
    HiddenWindow window{CreateWindowExW(0, L"STATIC", L"OP22 isolated D3D9 probe", WS_OVERLAPPEDWINDOW,
        0, 0, 64, 64, nullptr, nullptr, GetModuleHandleW(nullptr), nullptr)};
    Require(window.hwnd != nullptr, "hidden window creation failed");
    std::unique_ptr<IDirect3D9, D3DRelease> d3d(Direct3DCreate9(D3D_SDK_VERSION));
    Require(bool(d3d), "Direct3DCreate9 failed");

    D3DPRESENT_PARAMETERS params{};
    params.Windowed=TRUE; params.SwapEffect=D3DSWAPEFFECT_DISCARD;
    params.hDeviceWindow=window.hwnd; params.BackBufferWidth=64; params.BackBufferHeight=64;
    params.BackBufferFormat=D3DFMT_UNKNOWN; params.BackBufferCount=1;
    IDirect3DDevice9* raw_device=nullptr;
    HRESULT hr=d3d->CreateDevice(D3DADAPTER_DEFAULT,D3DDEVTYPE_HAL,window.hwnd,
        D3DCREATE_SOFTWARE_VERTEXPROCESSING,&params,&raw_device);
    std::unique_ptr<IDirect3DDevice9, DeviceRelease> device(raw_device);
    CheckHR(hr,"CreateDevice"); Require(bool(device),"no device");

    IDirect3DTexture9* raw_native=nullptr;
    hr=device->CreateTexture(header.width,header.height,1,0,D3DFMT_DXT5,D3DPOOL_SYSTEMMEM,&raw_native,nullptr);
    ixray_dx9::Texture9Ptr native(raw_native);
    std::printf("Native 1x1 DXT5 CreateTexture HR=0x%08X\n", static_cast<unsigned>(hr));
    Require(hr==D3DERR_INVALIDCALL,"native DX9 should reject top-level 1x1 DXT5");

    IDirect3DTexture9* raw_gpu=nullptr;
    uint8_t first[4]={};
    hr=ixray_dx9::CreateTinyLegacyBCTexture(device.get(),header,bits,count,&raw_gpu,first);
    ixray_dx9::Texture9Ptr gpu(raw_gpu);
    CheckHR(hr,"CreateTinyLegacyBCTexture");
    Require(bool(gpu),"no fallback GPU texture");
    D3DSURFACE_DESC desc{};
    CheckHR(gpu->GetLevelDesc(0,&desc),"GetLevelDesc");
    Require(desc.Width==1 && desc.Height==1 && desc.Format==D3DFMT_A8R8G8B8 &&
        desc.Pool==D3DPOOL_DEFAULT && gpu->GetLevelCount()==1,"fallback wrong GPU resource");
    Require(first[0]==129 && first[1]==127 && first[2]==129 && first[3]==255,"unexpected decoded sample");
    std::printf("PASS final GPU upload 1x1 A8R8G8B8, rgba=(%u,%u,%u,%u), 1 mip\n",
        unsigned(first[0]),unsigned(first[1]),unsigned(first[2]),unsigned(first[3]));

#ifdef OP22_COMPARE_D3DX
    // Optional old engine utility-path comparison; informational, not assumption.
    D3DXIMAGE_INFO old_info{};
    hr=D3DXGetImageInfoFromFileInMemory(full_dds.data(),static_cast<UINT>(full_dds.size()),&old_info);
    if (SUCCEEDED(hr)) {
        IDirect3DTexture9* raw_old=nullptr;
        hr=D3DXCreateTextureFromFileInMemoryEx(device.get(),full_dds.data(),
            static_cast<UINT>(full_dds.size()),D3DX_DEFAULT_NONPOW2,D3DX_DEFAULT_NONPOW2,
            old_info.MipLevels,0,old_info.Format,D3DPOOL_SYSTEMMEM,D3DX_DEFAULT,D3DX_DEFAULT,
            0,&old_info,nullptr,&raw_old);
        ixray_dx9::Texture9Ptr old(raw_old);
        std::printf("Original D3DX-style CreateTextureFromMemoryEx HR=0x%08X\n",static_cast<unsigned>(hr));
        if (SUCCEEDED(hr) && old) {
            D3DSURFACE_DESC old_desc{};
            CheckHR(old->GetLevelDesc(0,&old_desc),"old GetLevelDesc");
            std::printf("Observed D3DX utility output %ux%u format=0x%08X levels=%u\n",
                old_desc.Width,old_desc.Height,static_cast<unsigned>(old_desc.Format),old->GetLevelCount());
        }
    }
#else
    (void)full_dds;
#endif
}

static void ProbeFile(const std::filesystem::path& path,bool gpu)
{
    std::ifstream input(path,std::ios::binary);
    Require(bool(input),"input DDS missing");
    std::vector<uint8_t> data((std::istreambuf_iterator<char>(input)), std::istreambuf_iterator<char>());
    const std::array<uint8_t,16> expected_block={0xff,0xff,0,0,0,0,0,0,0x10,0x84,0xcf,0x7b,0xaa,0xab,0xab,0xab};
    Require(data.size()==144,"test is for exact original 144-byte DDS");
    const DDS_HEADER* header=nullptr;const uint8_t* bits=nullptr;size_t count=0;
    CheckHR(LoadTextureDataFromMemory(data.data(),data.size(),&header,&bits,&count),"LoadTextureDataFromMemory");
    Require(header && bits && count==16 && std::memcmp(bits,expected_block.data(),16)==0,"unexpected original block");
    Require(ixray_dx9::TinyLegacyBCFormat(*header,count)==DXGI_FORMAT_BC3_UNORM,"expected tiny BC3 eligibility");
    DirectX::ScratchImage decoded;
    CheckHR(ixray_dx9::DecodeTinyLegacyBC(*header,bits,count,decoded),"DirectXTex Decompress");
    const auto* rgba=decoded.GetImage(0,0,0);
    Require(rgba && rgba->width==1 && rgba->height==1 && rgba->format==DXGI_FORMAT_R8G8B8A8_UNORM,"wrong decoded metadata");
    std::printf("DirectXTex logical RGBA=(%u,%u,%u,%u)\n",unsigned(rgba->pixels[0]),unsigned(rgba->pixels[1]),unsigned(rgba->pixels[2]),unsigned(rgba->pixels[3]));
    Require(rgba->pixels[0]==129 && rgba->pixels[1]==127 && rgba->pixels[2]==129 && rgba->pixels[3]==255,"DirectXTex and reference texel differ; inspect codec rounding");

    // Distinct synthetic R/B test only in memory to validate endian/swizzle and row padding.
    std::array<uint8_t,4> sample={17,34,51,68};
    DirectX::Image artificial{1,1,DXGI_FORMAT_R8G8B8A8_UNORM,4,4,sample.data()};
    std::array<uint8_t,12> target;target.fill(0xCD);
    ixray_dx9::CopyTinyRGBAtoBGRA(artificial,target.data(),target.size());
    Require(target[0]==51 && target[1]==34 && target[2]==17 && target[3]==68 && target[4]==0xCD,"BGRA or row padding corrupted");

    DDS_HEADER unsuitable=*header;
    unsuitable.width=4;unsuitable.height=4;
    Require(ixray_dx9::TinyLegacyBCFormat(unsuitable,16)==DXGI_FORMAT_UNKNOWN,"normal BC resource must use native path");
    unsuitable=*header;unsuitable.width=1;unsuitable.height=5;
    Require(ixray_dx9::TinyLegacyBCFormat(unsuitable,32)==DXGI_FORMAT_UNKNOWN,"larger NPOT must not use tiny fallback");
    unsuitable=*header;unsuitable.mipMapCount=2;
    Require(ixray_dx9::TinyLegacyBCFormat(unsuitable,32)==DXGI_FORMAT_UNKNOWN,"mip chain excluded");
    unsuitable=*header;unsuitable.ddspf.fourCC=MAKEFOURCC('D','X','T','4');
    Require(ixray_dx9::TinyLegacyBCFormat(unsuitable,16)==DXGI_FORMAT_UNKNOWN,"premultiplied-alpha DXT4 excluded");
    Require(ixray_dx9::TinyLegacyBCFormat(*header,15)==DXGI_FORMAT_UNKNOWN,"truncated payload excluded");
    Require(ixray_dx9::TinyLegacyBCFormat(*header,17)==DXGI_FORMAT_UNKNOWN,"trailing data excluded");

    std::printf("PASS CPU DirectXTex decoding, channel copy, tiny-scope guards\n");
    if (gpu) ProbeGpu(*header,bits,count,data);
}

int wmain(int argc,wchar_t**argv)
{
    try {
        bool gpu=false;int count=0;
        for(int i=1;i<argc;++i) {
            if(std::wstring(argv[i])==L"--gpu"){gpu=true;continue;}
            ProbeFile(std::filesystem::path(argv[i]),gpu);++count;
        }
        Require(count>0,"usage: tiny_bc_probe.exe [--gpu] <original DDS> ...");
        return 0;
    } catch(const std::exception& e) {
        std::printf("FAIL: %s\n",e.what());return 1;
    }
}
