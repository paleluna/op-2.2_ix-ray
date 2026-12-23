# Audio and particle resource audit (read-only)

No missing exact original active audio/visual asset requiring restoration was found. No candidate patch, no substitute, no live/game run.

## Actual runtime evidence

wave6-article-create, wave6-readonly-suite, wave7-article-load-alife and wave7-native-armor-suite logs contain normal OpenAL initialization, sound cache and script loads, but no named missing sound, invalid Vorbis metadata, missing particle, failed wave open or source-info/max-distance fatal. SDL3 WASAPI ManagementThreadMainloop appeared in wave7 article-load stack listing as another thread, not evidence of a sound-file failure. Prior wave6 pioner_02 visual texture issue separately fixed. Do not treat absence of a log warning as proof that all later sounds have actually played.

## All-level audio

- Original game_maps_single.ltx explicitly configures 64 level music sections, all exist. l05_bar has no music_tracks declaration in original, not missing extraction. 218 unique music bases in game_levels_music.ltx; zero direct stereo .ogg, all 436 exact _l/_r files present. IX level_sounds.cpp:64–79 checks direct .ogg, otherwise creates both _l/_r; :82–93 explicit volume/time params, :139–147 applies configured volume. No missing soundtrack file.
- Parsed actual Ogg page packet boundaries and Vorbis identification/comment headers for all 436 pair files. 427 first X-Ray comments correct v3; 9 have normal textual encoder comments, not binary X-Ray metadata: hospital1 L/R, amb_labx8_always L/R, amb_x17_lab2 L/R, amb_x17_lab3 L/R, amb_damned1 L. All nine valid identification headers mono 44100 Hz. Older authentic original OP logs already report invalid comments for labx8 and x17 pairs. Each exact DEV file directly byte-compared with original db_sounds_1 payload, hence original producer metadata, not changed/corrupt extraction; damned1 R counterpart also exact original and valid X-Ray comment.
- SoundRender_Source_loader.cpp:68–107 safely tests first comment size/version and logs invalid metadata; CSoundRender_Source constructor defaults min distance1, max & AI distance300, base volume1, game type0. Audio header/rate/channel values from actual Vorbis info independently; music volume set by LTX. No reason to rewrite original music or synthesize metadata from a neighboring channel when no actual failure. Full Vorbis audio stream and audible playback not independently decoded here.
- All existing 41 level.snd_static files parse original nested chunk0 sound names; 142 unique directly referenced OGG sounds, zero unavailable local or global file. Other 24 levels' original archives omit static sound file; engine level_sounds.cpp:165–175 guards existence. Original $no_sound.ogg fallback exists in DEV (3607 bytes), original db_sounds_2 record at offset36 size3607 CRC5f84ccbd, direct-byte verified, not a new substitute.

Exact original nine OGG records (offset, size, archive CRC32):
hospital1_l 507942110 4873262 be73972a; hospital1_r 512815372 4886282 80b3582d.
labx8_always_l 601904551 2250887 31e57cef; labx8_always_r 604155438 2232408 442d4384.
x17_lab2_l 1145254381 8682665 7d848406; x17_lab2_r 1153937046 8312110 e67bea80.
x17_lab3_l 1162249156 9291333 3353cc58; x17_lab3_r 1171540489 9287960 f98df208.
damned1_l 345624267 2985863 0883f0c0; counterpart damned1_r 348610130 2937906 e44a4117.
For first eight files the first comment is ASCII "Sony Ogg Vorbis 1.0 Final"; ninth is "ENCODER=libsndfile", not known X-Ray version. Native defaults preserve ordinary playable music.

## UI/tutorial/movie audio

113 unique explicit active path-like UI sound references across XML (comments excluded), 300 instances: 216 ordinary direct present; 75 video stereo pair present; 6 video direct present; 3 direct missing. IX UIGameTutorialVideoItem.cpp:97–112 direct or _l/_r pair, so missing single .ogg for movie/dream/credits is not error. All 78 active movie sound nodes resolve (72 pair + 6 direct), each of 3 credit aspect variants resolves pair.

The only unavailable direct paths are characters_voice/scenario/presentation/start_agr, start_bar, start_yan in original-identical game_tutorials.xml:622/647/672, sections agroprom_tutorial/bar_tutorial/yantar_tutorial. Static scan scripts and configs finds no callsites beyond those definitions. Original OP archive has no unprefixed Russian files, only exact sounds/eng/characters_voice/scenario/presentation/start_agr.ogg, start_bar.ogg, start_yan.ogg (db_sounds_2 offsets197449615/197622282/197648405 CRC99069cab/5ef0b823/0a750464); those already exist in DEV, byte-identical. Original xrSound.dll FUN_180046c30 pseudocode:57670–57697 uses requested direct path, $level$ or $game_sounds$, not implicit language prefix in loader. IX direct simple-item loader matches that; do not copy English voice into nonexistent Russian path. If actual tutorial runs, verify intended language and script path first. Missing asset support in IX uses original $no_sound.ogg rather than fatal source open. No original missing named file eligible for restoration.

## Particle resources

Main particles.xr is byte-identical original db_adata_0 offset31217602 size7178794 CRC5b04d567 SHA25650803040bec790327aba1cd8cc013d860bff6c1b60cc433bf42908e2d9e3682e. Original library version1, 3120 PE records and 766 PG records, unique within each type. 53 names overlap distinct types (not same-type duplicates). IX CPSLibrary::OnCreate loads main original binary then Load2 loose add-ons; log "Loaded particles :11" is files.size() in PSLibrary.cpp:305 (not total effect count), 11 current loose names all overlap original library. All 40 level.ps_static files parse (724 actual static records, 98 unique reference names); all reference names present. Followed purely named group/child dependencies, 250 unique names all present, none depend on loose overrides. All 47 normalized sprite texture paths for those actual static deps present (legacy extension stripping and comma-separated lists handled). No missing static visual resource and no need to change particle behavior/engine or orig file. Later script-created effects still require actual runtime testing.
