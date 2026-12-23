#!/usr/bin/env python3
"""Synthetic external proof checker validation only (never claims actual game runtime)."""
from pathlib import Path
import cse_v136_mass_runtime_installer as module
h,_=module.deps(module.DEFAULT_REPO)
fixture='''POST_INTRO_READY intro_dream_done=1 observed_busy=1 ui_shown=1 tutorial_active=0 paused=0 receiver=0 retry_pending=0 actor_talking=0 stable_ticks=3
VENDOR_CURSOR mode=candidate name=esc_zvezdochet id=6379 start=2 prefix_stop=70 raw_graph_offset=70 gap=0 graph=199 flags=1,0 state_total=284
FULL_VENDOR_READ name=esc_zvezdochet id=6379 no packet readback
VENDOR_CURSOR mode=candidate name=peshera_shaxter id=37567 start=2 prefix_stop=69 raw_graph_offset=69 gap=0 graph=2863 flags=1,0 state_total=257
FULL_VENDOR_READ name=peshera_shaxter id=37567 no packet readback
STORY_READ_PASS vendors=2 cave_box=1 no STATE_Read/UPDATE_Read on quest entities
MASS_CURSOR role=legacy_map id=9 start=56 stop=69 total=69 flag=0 mass=0.300000012 upgrades=0 graph_bits=2823 accessor_graph_bits=2823 node_bits=539883 accessor_node_bits=539883
LEGACY_MAP_READ_PASS name=atp_bread1 id=9 original_version=118 default_mass=0.300000012 no packet readback
DISPOSABLE_BREAD caller-created actor-owned id=39168
CLIENT_PARENT_READY actual actor inventory membership id=39168
MASS_CURSOR role=default id=39168 start=56 stop=69 total=69 flag=0 mass=0.300000012 upgrades=0 graph_bits=199 accessor_graph_bits=199 node_bits=373155 accessor_node_bits=373155
DEFAULT_NOOP_PASS id=39168 default_mass=0.300000012 client_mass=0.300000012 state_bytes=67 update_bytes=1
BEFORE_WEIGHT_CHANGE id=39168 original_mass=0.300000012 requested_mass=5.25 actor_total=20.3000011
MASS_CURSOR role=changed id=39168 start=56 stop=69 total=69 flag=1 mass=5.25 upgrades=0 graph_bits=199 accessor_graph_bits=199 node_bits=373155 accessor_node_bits=373155
WEIGHT_CHANGE_PASS id=39168 original_mass=0.300000012 changed_mass=5.25 client_mass=5.25 total_before=20.3000011 total_after=25.25 state_bytes=67 update_bytes=1 only_mass_tail_changed=1
TRUE_NOOP_PASS id=39168 override_mass=5.25 client_mass=5.25 native_state_and_update_exact=1
PASS actual v136 CSE mass default false and native true override; both no-op byte exact
'''
assert module.check_evidence(fixture,h)['disposable_id']==39168
bad=[fixture.replace('tutorial_active=0','tutorial_active=1',1),fixture.replace('gap=0','gap=2',1),fixture.replace('role=changed id=39168','role=changed id=9',1),fixture.replace('role=default id=39168 start=56 stop=69 total=69 flag=0','role=default id=39168 start=56 stop=69 total=69 flag=1',1),fixture.replace('total_after=25.25','total_after=24.25',1),fixture.replace('node_bits=373155 accessor_node_bits=373155','node_bits=373155 accessor_node_bits=373154',1),fixture.replace('state_bytes=67 update_bytes=1','state_bytes=66 update_bytes=1',1),fixture.replace('TRUE_NOOP_PASS','FALSE_NOOP_PASS',1),fixture.replace('mass=0.300000012','mass=0.400000012',1),fixture+fixture]
for q in bad:
    try:module.check_evidence(q,h)
    except ValueError:pass
    else:raise AssertionError('tampered log accepted')
print('PASS synthetic checker positive and ten tamper cases (intro/gap/id/flag/actor total/native bits/size/marker/default/duplicate) rejected; not actual runtime')
