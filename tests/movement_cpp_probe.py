from pathlib import Path
import hashlib,json,sys
if sys.argv[1:] not in (['apply'], ['restore']): raise SystemExit('expected apply or restore')
s=Path('.local/ixray-source/src/xrGame')
bk=Path('.local/movement-diagnostic')
bk.mkdir(exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
caller=s/'Actor.cpp'
setter=s/'script_game_object_script.cpp'
binder=s/'script_binder.cpp'
before=r'''		// Dev instrumentation only. Execute stock controls on a grounded, live actor.
		static int frame16 = 0;
		static bool ran16 = false;
		static int steps16 = 0;
		auto* movement16 = character_physics_support()->movement();
		auto mask16 = [&]() {
			return (conditions().MovementRestricted(CActorCondition::no_jump) ? 1 : 0)
				| (conditions().MovementRestricted(CActorCondition::no_sprint) ? 2 : 0)
				| (conditions().MovementRestricted(CActorCondition::no_walk_normal) ? 4 : 0)
				| (conditions().MovementRestricted(CActorCondition::no_walk_any) ? 8 : 0);
		};
		op16_frame=++frame16;
		if (frame16 <= 10 || frame16%20 == 0)
			Msg("OP16 frame=%d env=%d mask=%d jumpDelay=%.4f block=%d y=%.5f",frame16,int(movement16->Environment()),mask16(),m_fJumpTime,int(m_block_sprint_counter),Position().y);
		if (!ran16 && movement16->Environment()==CPHMovementControl::peOnGround && m_fJumpTime<=0.f && !m_bJumpKeyPressed && CurrentGameUI() && g_Alive())
		{
			luabind::functor<void> send;
			if (ai().script_engine().functor("bind_actor.op16_send", send))
			{
				ran16 = true;
				const auto init16=mask16();
				const auto stick=leftStickThreshold;
				const u32 wish=mstate_wishful, real=mstate_real, prev=mstate_old;
				const auto locks=m_block_sprint_counter;
				const auto blocked=bBlockSprint;
				const auto power=conditions().GetPower();
				auto warning=[](){return CurrentGameUI()->GetCustomStatic("cant_hunger_jump_sprint");};
				auto test=[&](const char* name,int mask,u32 input)
				{
					send(lua_game_object(),mask);
					mstate_wishful=input;
					leftStickThreshold.set(0.f,(input&mcFwd)?1.f:0.f);
					Fvector acc;
					float impulse=0;
					g_cl_CheckControls(input,acc,impulse,0.f);
					auto* msg=warning();
					if (input && !(input&mcCrouch))
						Msg("OP16 predicate=%s canJump=%d canSprint=%d canMove=%d",name,int(CanJump()),int(CanSprint()),int(CanMove()));
					Msg("OP16 case=%s mask=%d input=%u real=%u accel=%.4f jump=%.4f lock=%d ui=%d ttl=%.4f",name,mask16(),input,mstate_real,acc.magnitude(),impulse,int(m_block_sprint_counter),msg && msg->IsActual(),msg?msg->m_endTime:0.f);
				};
				const u32 sprint16=mcFwd|mcSprint;
				test("idle",7,0);
				test("base",0,mcFwd);
				test("sprint",0,sprint16);
				test("jumpDenied",1,sprint16|mcJump);
				test("sprintDenied",2,sprint16);
				test("combo",3,sprint16|mcJump);
				test("repeat",3,sprint16|mcJump);
				test("walk",4,mcFwd);
				test("walkSprint",4,sprint16);
				test("manualWalk",0,mcFwd|mcAccel);
				test("full",7,sprint16|mcJump);
				test("declared8",8,mcFwd);
				test("sprint8",8,sprint16);
				test("all",15,sprint16|mcJump);
				test("reset",0,sprint16);
				m_block_sprint_counter=locks+1;
				test("locked",3,sprint16);
				test("lockedReset",0,sprint16);
				m_block_sprint_counter=locks;
				bBlockSprint=true;
				test("weaponLock",0,sprint16);
				bBlockSprint=blocked;
				SetActorPower(0.f);
				test("exhausted",0,sprint16);
				SetActorPower(power);
				test("recovered",0,sprint16);
				test("nonActor",-1,sprint16);
				test("crouch",4,mcFwd|mcCrouch);
				g_cl_ValidateMState(0.f,0);
				send(lua_game_object(),init16);
				leftStickThreshold=stick;
				mstate_wishful=wish; mstate_real=real; mstate_old=prev;
				Msg("OP16 end mask=%d counter=%d",mask16(),int(m_block_sprint_counter));
			}
		}

		// Leave physics, contacts and jump cooldown in charge of the real frame.
		if (ran16 && steps16 < 50 && movement16->Environment()==CPHMovementControl::peOnGround)
		{
			++steps16;
			const u32 flags = steps16<=5 ? 7 : steps16<=10 ? 2 : 0;
			conditions().SetMovementRestrictions(flags);
			leftStickThreshold.set(0,1);
			mstate_wishful=mcFwd|mcSprint;
			if (steps16<=5 || steps16>=16) mstate_wishful |= mcJump;
		}
'''
after=r'''
		if (ran16 && frame16 <= 145)
			Msg("OP16 physics=%d mask=%d env=%d input=%u real=%u accel=%.4f jump=%.4f xyz=%.5f,%.5f,%.5f vy=%.4f",steps16,mask16(),int(movement16->Environment()),mstate_wishful,mstate_real,NET_SavedAccel.magnitude(),NET_Jump,VPUSH(Position()),movement16->GetVelocity().y);
'''
def cr(t):return t.encode().replace(b'\n',b'\r\n')
def change(p,b):
 if p==binder:
  a=b'\tPROF_EVENT("CScriptBinder::shedule_Update");'
  assert b.count(a)==1
  return b.replace(a,a+cr('''
	extern int op16_frame;
	if (op16_frame>0 && op16_frame<145) return;
'''))
 if p==caller:
  h=b'void CActor::UpdatePlayerView()'
  assert b.count(h)==1
  b=b.replace(h,b'int op16_frame=0;\r\n'+h)
  a=b'\t\tg_cl_CheckControls(mstate_wishful, NET_SavedAccel, NET_Jump, dt);'
  z=b'\r\n\t\tg_Physics(NET_SavedAccel, NET_Jump, dt);'
  assert b.count(a)==b.count(z)==1
  return b.replace(a,cr(before)+a).replace(z,z+cr(after))
 a=b'\t\tactor->conditions().SetMovementRestrictions(mask);'
 assert b.count(a)==1
 return b.replace(a,cr('''	{
		auto& c=actor->conditions();
		Msg("OP16 setter before=%d%d%d%d request=%u",c.MovementRestricted(CActorCondition::no_walk_any),c.MovementRestricted(CActorCondition::no_walk_normal),c.MovementRestricted(CActorCondition::no_sprint),c.MovementRestricted(CActorCondition::no_jump),mask);
		actor->conditions().SetMovementRestrictions(mask);
	}'''))
changes={}
for p in (caller,setter,binder):
 q=bk/p.name
 if not q.exists():
  assert sys.argv[1]=='apply' and b'OP16' not in p.read_bytes() and b'op16_frame' not in p.read_bytes()
  q.write_bytes(p.read_bytes())
 a=q.read_bytes()
 b=change(p,a)
 assert p.read_bytes() in (a,b),p
 changes[p]=(a,b)
for p,(a,b) in changes.items():
 p.write_bytes(a if sys.argv[1]=='restore' else b)
 print(p.name,sha(a),sha(b),sha(p.read_bytes()))
