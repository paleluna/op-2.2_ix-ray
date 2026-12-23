# DX9 valid tiny BC/DXT DDS — renderer-only candidate

## Deliverable

candidate.patch consists of 2 files (new TinyLegacyBC9.h and dx9Texture.cpp). SHA256 d8a0bd0135fbb32603bf361aea47e07bc0c6a17e8ae222e2f290f55885532e06. git apply --check --whitespace=nowarn exit 0. sha256.json / verification.json independently check exact before/after hashes for existing cpp and absence/after hash of the new header. test_reference.py passed real asset inspection, independent integer/rational sample decode, 17 scope-boundary cases, and exclusion of large odd-size pfx texture. tiny_bc_probe.cpp is an optional test of the actual production helper after patch application. No source, asset, live game, Git index or build edited/executed by this agent; no DirectXTex or GPU C++ execution claimed yet.

## Evidence

- Original / dev DDS 1/1_123_bump.dds and 1/1_123_bump#.dds are identical, 144 bytes each, SHA256 893affc3312f1171f9e80f04d9a31355ddcd0c5b3a88f6b2d5ea03ca6db14856. Complete 128-byte valid legacy DDS header (size124 + pixel format size32), logical width/height1, mip count1, DXT5, 16-byte payload ffff0000000000001084cf7baaababab. Logical pixel (x=0,y=0) from BC3 color selector2 and alpha selector0 = RGBA(129,127,129,255). Both integer RGB565 expansion and normalized rational interpolation give that same 8-bit result. No substitute flat artificial normal map; exact source texture sample retained including alpha.
- Microsoft Direct3D9 D3DFORMAT docs: https://learn.microsoft.com/en-us/windows/win32/direct3d9/d3dformat . D3D9 rejects creation of top-level DXTn surfaces whose dimensions aren't multiples of four. DDS container can still contain valid 1x1 compressed block; Microsoft DDS layout formula https://learn.microsoft.com/en-us/windows/win32/direct3ddds/dds-file-layout-for-textures requires min block 8/16 bytes. DirectXTex Decompress documentation https://github.com/microsoft/DirectXTex/wiki/Decompress explicitly permits arbitrary-size input images supported by its CPU decoder even though Direct3D rejects top-level nonmultiples of four. This is format/device compatibility, not asset corruption.
- Runtime actual HRESULT 0x8876086C = D3DERR_INVALIDCALL. IX DDSTextureLoader9.h:1005-1014 calls native CreateTexture with exact 1x1 DXT5 and returns that HRESULT; at :1039 surface block size math would correctly consume one 16-byte block, but CreateTexture never succeeds. DX9 texture_load then used the non-existing fallback image. The old diagnostic passed bitData/bitSize (payload only, not full DDS; pointer was also after FS.r_close), falsely describing valid raw 16-byte payload as Invalid DDS.
- Original OP R1 FUN_180027c70 and R2 FUN_180035270 both use D3DXGetImageInfoFromFileInMemory + D3DXCreateTextureFromFileInMemoryEx (width/height -2 = D3DX_DEFAULT_NONPOW2, source format and mips, SYSTEMMEM). D3DX utility can adjust unsupported dimensions/format per https://learn.microsoft.com/en-us/windows/win32/direct3d9/d3dxcreatetexture . It is a different creation path from IX direct native loader; exact resulting dimensions/format in the original runtime are NOT established solely by decompilation. Optional standalone compare can measure this.
- Existing IX dx9Texture.cpp:75-85 Reduce() unconditionally clamps width and height >=4; sending uncompressed 1x1 into TW_LoadTextureFromTexture would create 4x4 and copy only one pixel, leaving remaining data undefined. Must explicitly bypass for verified tiny input rather than naively decompress then use normal mip-reduction path.
- Existing renderer already uses installed DirectXTex 2024.6.5.1: dx9Texture.cpp includes DirectXTex.h and calls metadata parser. Local installed header DirectXTex.h:382-389, 423, 830 verifies Image fields, ScratchImage::GetImage, and Decompress(const Image&, DXGI_FORMAT, ScratchImage&). No new dependency.

## Candidate behavior

The native loader still runs first. New path activates only on D3DERR_INVALIDCALL, no T_sysmem returned, valid original DDS header, exactly one legacy DXT1/3/5 compressed block (8/16 bytes), 2D logical dimensions 1..4 with at least one <4, single mip, no DX10 extension, no volume/cube, correct header sizes and linear pitch if declared. Larger odd-size textures (pfx/pioner_02.dds 475x541) are intentionally left unchanged. Unknown format, DXT2/4 premultiplied-alpha, bad/truncated/extra block, normal valid DXT4x4, multi-mip chains and unsupported dims stay on existing path.

Decodes original block through already linked DirectXTex to R8G8B8A8_UNORM, checks decoded metadata/pitch, copies logical rows in exact BGRA byte order into same-size 1-mip A8R8G8B8 system-memory D3D9 texture, and uploads via UpdateTexture to matching default-pool GPU texture. No resize, no mip synthesis, no color-space transform, no component loss, no hardcoded replacement pixel. Returns final GPU resource directly, bypassing broken generic min-4x4 Reduce. COM RAII cleans any failed partial resources. Allocation/decode/upload failures preserve old fallback with original native error. No broad retry on OOM/device loss.

On successful fallback reports exact texture filename, original dimensions/FourCC, real first decoded RGBA sample, output A8R8G8B8. For the two current files expected RGBA (129,127,129,255), but runtime DirectXTex actual output still to verify. Corrected 2D failure diagnostic now reads original complete DDS while reader alive, reports D3DERR_INVALIDCALL explicitly rather than wrong audio-format string. Existing unrelated cube diagnostic path deferred; no scope XR/UI shader/material edits.

## Validation / optional standalone test

After parent merges candidate, ordinary DX9 renderer build is required (header-only helper included by dx9Texture.cpp). Existing project links DirectXTex. Run real new-game smoke and look for these specific markers for both files (path separators may vary):
  * DX9 tiny BC fallback [1\1_123_bump] 1x1 DXT5 -> A8R8G8B8, RGBA[0]=(129,127,129,255)
  * DX9 tiny BC fallback [1\1_123_bump#] 1x1 DXT5 -> A8R8G8B8, RGBA[0]=(129,127,129,255)

No D3D texture error/fallback for those two paths. Other preexisting warnings, e.g. pfx/pioner_02 odd dimensions, should remain and now show actual DDS header instead of invalid payload warning. Verify before/after both source texture SHA identical, no missing-texture artifact, renderer does not crash. An old DXT texture output may have expanded dimensions due D3DX utility; preserve logical DDS dimensions here by design, actual prior GPU output comparison optional.

Reference read-only test (already passed):
    python -B "$stage\test_reference.py" --game-root "$dev"

Optional standalone production helper probe (not built/run by agent). Run from x64 VS Developer PowerShell, after staging patch applied; compile output only into stage:
    $local = 'C:\2. Git\op-2.2_ix-ray\.local'
    $stage = "$local\agent-staging\tiny-bc"
    $renderer = "$local\ixray-source\src\Layers\xrRenderDX9"
    $tex = "$local\nuget\packages\directxtex_desktop_2019\2024.6.5.1"
    $math = "$local\nuget\packages\directxmath\2024.2.15.1"
    cl.exe /nologo /std:c++17 /EHsc /MD /I"$renderer" /I"$tex\include" /I"$math\include" "$stage\tiny_bc_probe.cpp" "$tex\native\lib\x64\Release\DirectXTex.lib" d3d9.lib d3d11.lib d3dcompiler.lib dxgi.lib dxguid.lib ole32.lib uuid.lib windowscodecs.lib /Fo:"$stage\tiny_bc_probe.obj" /Fe:"$stage\tiny_bc_probe.exe"
    $dev = 'D:\2. Games\2. InstalledGames\ОП-2.2. dev'
    & "$stage\tiny_bc_probe.exe" "$dev\gamedata\textures\1\1_123_bump.dds" "$dev\gamedata\textures\1\1_123_bump#.dds"

Default test CPU-only actual DirectXTex decoder and production eligibility/swizzle, checks sample values, alternate distinct-channel memory sample and row padding. If DirectXTex output differs by codec rounding, test fails visibly: inspect rather than silently adjust expected source or swizzle. Optional --gpu before file arguments creates its own hidden D3D9 test window/device, verifies direct DXT5 invalid-call and helper creates exact 1x1 DEFAULT A8R8G8B8 with one mip + successful upload. Run only after stopping game/root renderer tests. No game or resource writes, no rendered-pixel readback claimed. Optional OP22_COMPARE_D3DX build macro plus installed microsoft.dxsdk.d3dx/9.29.952.8/build/native/include and release/lib/x64/d3dx9.lib can compare observed old D3DX utility output on same GPU; not required for candidate. Ensure runtime d3dx DLL available if using that optional branch.

No claims that all invalid-DDS warnings fixed. Only confirmed tiny BC input path is addressed.
