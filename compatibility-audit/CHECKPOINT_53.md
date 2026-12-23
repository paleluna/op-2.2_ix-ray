# Checkpoint 53 — actual article reload + original ALife hook

Wave7 loaded actual fresh IX article save from Wave6. Dedicated marker verifies article ID and native priorities 0/1/2 survived. Original configured after_objs_load_callback completed with actual armor_manager initialization at load. Protected save SHA unchanged and temporary binder restored. [Actual test](../docs/RUNTIME_TEST_53_ARTICLE_LOAD_ALIFE_VERIFIED.json).

After both proved, independent native renderer failure on UI render path dxUIRender::PushPoint -> UIFrameLineWnd::DrawElements -> CUIScrollView, access violation writing dynamic vertex address. This is next P0, not article metadata loss. Agent investigating exact emitted vs reserved vertices/rectangle dimensions and old source behavior; no blind suppression.

Fresh Wave7 game with UUID + armor read-only suite in progress (packet arity test separate until exact fix built). Wave8 staged exact r_vec3 arity, missing spawn_id sentinel, fake-death virtual NPC distance, ID-based personal relation; renderer P0 candidate pending. Agent static asset audit: 65/65 levels core present, 4,381 archive paths, 30,927,915 GCT cells and 11,868 graph vertices validated, no missing core; 390 core files checksum verified, 260 size/header only. Runtime story transitions still not proven.
