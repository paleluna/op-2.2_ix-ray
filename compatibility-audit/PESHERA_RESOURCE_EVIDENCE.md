# Cordon to Peshera resource audit (read-only)

No missing required cave level asset was found. No candidate patch, no forced level change, no game run and no live file edits. The actual scripted transition must be tested separately; this audit validates resource integrity and expected format support, not runtime storyline progression.

## Source and byte integrity

evidence.json contains all original archive record offsets, CRC32 and complete original/DEV SHA256 values. The Russian index decryption + LZHUF parser previously validated in detail-resource was used. Selected raw records (all size_real==size_compr) were individually read, verified against archive CRC, and compared directly with DEV bytes, not just filenames.

- 23/23 levels/peshera files from original gamedata.db_levels_5, including level, AI, CFORM, game, GCT, geom/geomx, graph, spawn, level.ltx, static sounds, all ten local lightmaps, build.lights, level_sectors.ai.
- 12/12 levels/av_peshera files from gamedata.db_levels_0, distinct from actual target Peshera.
- game.graph from db_adata_0 (30,269,902 bytes), both map DDS from db_textures_3, three original config files game_levels.ltx, game_maps_single.ltx, game_levels_music.ltx from db_bdata_0: direct byte-identical.
- Existing weather_indoor.ltx is NOT original-identical: its only differences are ambient_env_NPP to ambient_env_npp on eight NPP-specific sections; an existing normalization unrelated to Peshera's indoor weather. Do not reverse. 41/42 exact original matches, all 42 source byte ranges verified (~54.45 MB).

## Grounded level identity and formats

Global game.graph v8, GUID d79ea606-9eb6-4c84-85b3-ef37b0dc3b5d, 65 levels, 11,868 vertices, 29,672 edges, 1,479,496 death points. Known arrays fit precisely and trailing 65×4 markers are all 4 (empty cross tables in v8 external-table format).

| name | ID / section (game_levels.ltx) | level GUID | AI node count | global graph vertex IDs |
|---|---|---|---:|---|
| peshera | 20 / level23 | 283ada90-660d-4e9a-b837-9ae911565fc6 | 32,341 | 2862–2880 (19) |
| av_peshera | 23 / level26 | c69c6d82-c3c7-4088-b4f7-1d18a9f7fedc | 172,637 | 2909–2987 (79) |

Original game_levels.ltx lines 200–204 and 218–222 correspond byte-for-byte, offset (3000,800,1000) and (4000,800,2000). Both level.ai SoC v8 headers, 56+21*n bytes exact; level.gct v8 header + 6*n cells exact. All level and game GUIDs agree; 100% of local AI cells map to the correct level's actual global graph vertex, no invalid ID, off-level ID, negative/NaN distance or graph-node index. IX xrGame/game_graph.cpp:16–20, 45–51 loads external level.gct for v8. xrGame/level_graph.cpp:101–135 explicitly converts SoC v8 compressed nodes. Both levels' main/geom headers XRLC=14 and CFORM version 4 match working Cordon files. No conversion/rebuild of game.graph, AI or level files justified.

## Map and texture/sound dependencies

- Actual Peshera shader chunk (fsL_SHADERS=2): 17 unique DDS references including all ten local lightmaps, all exist; av_peshera 12 unique DDS, all exist. Existing shader names are effects/glow, def_shaders/def_vertex, default; no cave-only shader reference. Level shader references listed in evidence.json.
- Both map DDS (map/map_peshera 512×512 DXT3; map/map_av_peshera 512×512 DXT5) original-identical. game_maps_single.ltx:246–251 and 270–275 set actual map name, bound_rect positive width/height, indoor and music_tracks. Both global_rect are points in the unmodified original configuration. IX UIMap.cpp:35–46 falls back to pGameIni SoC config when level.ltx omits level_map; UIMap.cpp:478–482 stores global rect, UIMapWnd.cpp:247–264 only emits debug diagnostics for intersections/out-of-bounds. A point global rect does not itself justify editing original geometry.
- All nine Peshera static sound records use ambient/waterdrops2 or waterdropspower, both present; av_peshera apc_run_gen present. Original music config maps peshera_musics to music/amb_peshera1/2, both exact _l/_r tracks exist in DEV, as original db_sounds_1; IX level_sounds.cpp:75–76 appends _l/_r. All four av_peshera configured stereo music pairs present.
- Indoor config include exists (configs/weathers/environment.ltx:23,31 maps indoor to sect_indoor); no missing required weather file.
- Optional absence isn't evidence of loss: level.snd_env and level.som absent from original and DEV (IX Level_load.cpp:123,129 guards FS.exist); level.env_mod optional (Environment_misc.cpp:789), level.details optional (DetailManager.cpp:383–385), level.hom optional (HOM.cpp:62–64 guard). Main level directory scan expects level, level.ltx, level.geom, level.cform (EngineApp.cpp:294–297); all present. Peshera has no portals, one sector, and exact original chunk layout.

## Runtime validation boundary

Run the legitimate Doctor-item storyline progression using actual scripts only when the root/level-agent test path is ready. Observe the actual level name ID20, graphics + graph load, no fatal resource/version error, local PDA map, sound/ambient load, then save/reload and exit according to intended storyline. Any new failure must be read from emitted log and attributed specifically. Static audit does not promise that an arbitrary event or item sequence succeeds, or full rendering correctness.
