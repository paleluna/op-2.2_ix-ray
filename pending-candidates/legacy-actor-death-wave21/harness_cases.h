
#define CHECK(x) do { if(!(x)){std::fprintf(stderr,"FAIL line %d: %s\n",__LINE__,#x);return 1;} }while(0)
void reset(CEntity& e){e=CEntity{};actor=&e;config=Config{};pSettings=&config;godmode=false;skip_calls=0;marker_count=0;}
int main(){CEntity e,n; int pass=0;
 reset(e);e.KillEntity(77);CHECK(e.events==1&&e.last.killer==77&&e.last.code==0&&e.deaths==1&&e.detaches==1&&e.death_times==1&&marker_count==1);++pass;
 reset(e);e.KillEntity(0);CHECK(e.events==1&&e.last.killer==0&&e.death_times==1);++pass;
 reset(e);config.enabled=false;e.KillEntity(77);CHECK(e.events==0&&e.deaths==1&&e.detaches==1&&e.death_times==0&&marker_count==0);++pass;
 reset(e);config.line=false;e.KillEntity(77);CHECK(e.events==0&&e.deaths==1&&marker_count==0);++pass;
 reset(e);config.section=false;e.KillEntity(77);CHECK(e.events==0&&e.deaths==1&&marker_count==0);++pass;
 reset(e);pSettings=nullptr;e.KillEntity(77);CHECK(e.events==0&&e.deaths==1);++pass;
 reset(e);e.cb.valid=true;e.KillEntity(77);CHECK(e.events==0&&e.cb.calls==1&&e.cb.killer==77&&e.deaths==1&&e.detaches==1);++pass;
 reset(e);config.enabled=false;e.cb.valid=true;e.KillEntity(77);CHECK(e.events==0&&e.cb.calls==1&&e.cb.killer==77);++pass;
 reset(e);e.detach_action=1;e.KillEntity(77);CHECK(e.events==0&&e.cb.calls==1&&e.deaths==1&&e.detaches==1);++pass;
 reset(e);e.cb.valid=true;e.detach_action=2;e.KillEntity(77);CHECK(e.events==1&&e.cb.calls==0&&e.deaths==1&&e.detaches==1);++pass;
 reset(e);e.detach_action=3;e.KillEntity(77);CHECK(e.events==1&&e.last.killer==42&&e.deaths==1&&e.detaches==1&&e.death_times==1&&marker_count==0);++pass;
 reset(e);e.detach_action=4;e.KillEntity(77);CHECK(e.events==0&&e.m_killer_id==42&&e.death_times==0&&marker_count==0);++pass;
 reset(e);e.already=true;e.KillEntity(77);CHECK(e.events==0&&marker_count==0);++pass;
 reset(e);godmode=true;e.KillEntity(77);CHECK(skip_calls==1&&e.events==0&&e.deaths==0&&e.detaches==0);++pass;
 reset(e);e.KillEntity(77,true);CHECK(e.events==1&&e.deaths==0&&e.detaches==0&&marker_count==0);++pass;
 reset(e);n=CEntity{};n.id=55;n.KillEntity(77);CHECK(n.events==1&&n.deaths==0&&n.detaches==0&&marker_count==0);++pass;
 reset(e);e.sp=false;e.KillEntity(77);CHECK(e.events==1&&e.deaths==0&&e.detaches==0);++pass;
 reset(e);e.server=false;e.KillEntity(77);CHECK(e.events==0&&e.event_gen==1&&e.death_times==1);++pass;
 reset(e);e.destroy=true;e.KillEntity(77);CHECK(e.events==0&&e.event_gen==0&&e.death_times==1);++pass;
 std::printf("PASS %d exact extracted KillEntity modeled cases\n",pass);return 0;
}
