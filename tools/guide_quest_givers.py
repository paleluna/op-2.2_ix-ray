#!/usr/bin/env python3
"""Conservative quest-giver join: authored producer -> dialog -> offer owner.

Static evidence only. A task objective target is NEVER a giver. Current
Wave29/other verified normal DEV aliases are read only when --dev-root is
explicitly passed. Cache is portable and relative to the selected DEV root.
"""
from __future__ import annotations

import argparse
import collections as C
import hashlib
import html
import json
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any

SCHEMA="op22-quest-givers-v1"
STORY="compatibility-audit/STORY_NAVIGATION/"
STORY_FILES=["story_graph.json","task_cards.json","source_manifest.json","short_labels.json",
             "native_geography.json","vendor_task_metadata.json"]
CACHE="quest-givers.json"
DYNAMIC="quest-dynamic-vendors.json"
DYNAMIC_GIVER="quest-dynamic-locations.json"
T=dict[str,Any]


def sha(path:Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()


def read_json(path:Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def dec(data:bytes) -> str:
    for enc in ("utf-8-sig","cp1251"):
        try:return data.decode(enc)
        except UnicodeError:pass
    return data.decode("utf-8","replace")


def clean_xml(text:str) -> str:
    return re.sub(r"<!--.*?(?:-->|$)",lambda m:re.sub(r"[^\r\n]"," ",m.group()),text,flags=re.S)


def clean_text(text:str) -> str:
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>","",text))).strip()


def key(ident:str) -> str:
    return ident.split(":",1)[1] if ":" in ident else ident


def relative_parts(path:str) -> list[str]:
    path=path.replace("\\","/").strip("/")
    p=PurePosixPath(path)
    if p.is_absolute() or ".." in p.parts or not p.parts or ":" in p.parts[0]:
        raise ValueError("Небезопасный относительный путь")
    return list(p.parts)


def latest_stage(root:Path) -> tuple[str,T]:
    values=[]
    for f in (root/"docs").glob("*NORMAL*QUALIFIED_STAGE_VERIFIED*.json"):
        try:j=read_json(f)
        except (OSError,ValueError):continue
        if not isinstance(j.get("aliases"),dict) or not isinstance(j.get("fsgame"),str):continue
        m=re.search(r"WAVE(\d+)",f.name)
        values.append(((int(m[1]) if m else -1,str(j.get("timestamp","")),f.name),f.relative_to(root).as_posix(),j))
    if not values:raise ValueError("Не найден манифест квалифицированной normal-сборки")
    _,rel,j=max(values,key=lambda x:x[0])
    return rel,j


class Sources:
    def __init__(self,root:Path,dev:Path,stage_rel:str,stage:T,manifest:T,labels:T,native:T,vendor:T):
        self.root=root.resolve()
        self.dev=dev.resolve()
        self.stage_rel=stage_rel
        self.stage=stage
        self.aliases=stage["aliases"]
        self.manifest=manifest["all_sources"]
        self.active_expected=manifest["active_registered_xml"]
        self.ru_manifest=labels["source_files"]
        self.vendor=vendor["source_sha256"]
        self.native=native
        self.checks={}
        self.texts={}
        self.warnings=[]
        self.active=C.defaultdict(set)
        self.active_unknown=[]
        self.ru=C.defaultdict(list)
        self.fsgame=self.bounded(self.aliases["fsgame"])
        self.fsgame_sha=sha(self.fsgame)
        if self.fsgame_sha!=stage["fsgame"]:
            raise ValueError("SHA текущего fsgame не совпал с выбранной normal-сборкой")
        fs=dec(self.fsgame.read_bytes())
        for variable,alias in (("game_config","config"),("game_scripts","scripts")):
            m=re.search(r"(?mi)^\$"+variable+r"\$\s*=\s*[^|]*\|[^|]*\|\s*\$fs_root\$\s*\|\s*([^|\r\n]+)",fs)
            if not m or m[1].strip().rstrip("\\/")!=self.aliases[alias].rstrip("\\/"):
                raise ValueError("fsgame не подтверждает "+variable+" alias")
        self.config=self.bounded(self.aliases["config"])
        self.scripts=self.bounded(self.aliases["scripts"])
        if not self.config.is_dir() or not self.scripts.is_dir():raise ValueError("Нет подтверждённых alias-корней")
        self.system_sha=sha(self.config/"system.ltx")
        expected_system=stage.get("config",{}).get("system_sha256")
        if expected_system and self.system_sha!=expected_system:
            raise ValueError("system.ltx не совпал с манифестом normal-сборки")
        self.read_active()
        self.spawn_sha=sha(self.bounded("gamedata/spawns/all.spawn"))
        self.graph_sha=sha(self.bounded("gamedata/game.graph"))
        self.native_verified=(self.spawn_sha==native["all_spawn"]["sha256"] and self.graph_sha==native["graph"]["sha256"])
        if not self.native_verified:self.warnings.append("all.spawn/game.graph отличается: локации квестодателя не считаются подтверждёнными")
        self.read_ru()
    def bounded(self,relative:str) -> Path:
        p=self.dev.joinpath(*relative_parts(relative))
        q=p.resolve()
        if not q.is_relative_to(self.dev):raise ValueError("Путь выходит за пределы DEV")
        return q
    def mapped(self,rel:str) -> str:
        rel=rel.replace("\\","/")
        if rel.startswith("configs/"):return self.aliases["config"].rstrip("/\\")+"/"+rel[8:]
        if rel.startswith("scripts/"):return self.aliases["scripts"].rstrip("/\\")+"/"+rel[8:]
        return "gamedata/"+rel
    def get_path(self,rel:str)->Path:
        return self.bounded(self.mapped(rel))
    def expected_hash(self,rel:str) -> str|None:
        if rel in self.vendor:return self.vendor[rel]
        if rel in self.manifest:return self.manifest[rel]["sha256"]
        if rel in self.ru_manifest:return self.ru_manifest[rel]["sha256"]
        return None
    def check(self,rel:str) -> bool:
        if rel not in self.checks:
            want=self.expected_hash(rel)
            try:
                p=self.get_path(rel)
                got=sha(p) if p.is_file() else None
            except (OSError,ValueError):got=None
            self.checks[rel]={"expected_sha256":want,"actual_sha256":got,"path":self.mapped(rel),"ok":bool(want and got==want)}
        return bool(self.checks[rel]["ok"])
    def text(self,rel:str) -> str:
        if rel not in self.texts:self.texts[rel]=clean_xml(dec(self.get_path(rel).read_bytes()))
        return self.texts[rel]
    def active_edge(self,rel:str)->bool:
        # All registered XML anchors must also be in the current include tree.
        return rel not in self.active_expected or bool(set(self.active_expected[rel]) & self.active.get(rel,set()))
    def proof(self,rel:str,line:Any,role:str)->T:
        ok=self.check(rel) and self.active_edge(rel)
        return {"source":rel,"path":self.mapped(rel),"line":line,"relation":role,"verified":ok}
    def native_proof(self,line:Any,role:str)->T:
        return {"source":"spawns/all.spawn","path":"gamedata/spawns/all.spawn","line":"@"+hex(line) if isinstance(line,int) else str(line),"relation":role,"verified":self.native_verified}
    def read_active(self):
        def setting(text,section,name):
            m=re.search(r"(?mi)^\s*\["+re.escape(section)+r"\][^\n]*\n(.*?)(?=^\s*\[|\Z)",text,re.S|re.M)
            if not m:return []
            q=re.search(r"(?mi)^\s*"+re.escape(name)+r"\s*=\s*([^;\r\n]+)",m[1])
            return [x.strip().strip('"') for x in q[1].split(",") if x.strip()] if q else []
        system=dec((self.config/"system.ltx").read_bytes())
        def inc(rel,k,stack):
            pair=(rel,k)
            if pair in stack:return
            try:p=self.get_path(rel)
            except ValueError:return
            if not p.is_file():return
            self.active[rel].add(k)
            text=self.text(rel)
            for m in re.finditer(r'(?mi)^[ \t]*#include[ \t]+"([^"\r\n]+)"',text):
                n=m[1].replace("\\","/")
                choices=["configs/"+n,str(PurePosixPath(rel).parent/n)]
                for v in choices:
                    try:
                        if self.get_path(v).is_file():
                            inc(v,k,stack|{pair});break
                    except ValueError:pass
        for sect,field,kind in [("dialogs","files","dialog"),("profiles","specific_characters_files","profile"),
                                ("profiles","files","npc_profile"),("info_portions","files","info"),
                                ("game_tasks","files","task"),("encyclopedia","files","article")]:
            for n in setting(system,sect,field):
                inc("configs/gameplay/"+n+("" if n.lower().endswith(".xml") else ".xml"),kind,set())
        self.active_unknown=sorted(rel for rel,k in self.active_expected.items() if not set(k)&self.active.get(rel,set()))
        if self.active_unknown:self.warnings.append(f"{len(self.active_unknown)} прежних XML отсутствуют в текущем дереве регистраций")
    def read_ru(self):
        folder=self.config/"text"/"rus"
        if not folder.is_dir():return
        for f in sorted(folder.glob("*.xml")):
            if f.name.lower().startswith("mod_") or not f.resolve().is_relative_to(self.config.resolve()):continue
            if f.stat().st_size>8*1024*1024:continue
            data=f.read_bytes();s=clean_xml(dec(data));rel="configs/text/rus/"+f.name
            digest=hashlib.sha256(data).hexdigest()
            at=0;line=1
            for m in re.finditer(r'<string\s+id\s*=\s*["\']([^"\']+)["\'][^>]*>\s*<text[^>]*>(.*?)</text>\s*</string>',s,re.S|re.I):
                line+=s.count("\n",at,m.start());at=m.start()
                label=clean_text(m[2])
                if not label or len(label)>120 or "\\n" in label:continue
                q={"id":m[1],"label":label,"source":rel,"path":self.mapped(rel),"line":s.count("\n",0,m.start())+1,
                   "sha256":digest,"relation":"Русская локализация","verified":True}
                self.ru[m[1].casefold()].append(q)
    def label(self,token:str)->T|None:
        exact=[x for x in self.ru.get(token.casefold(),[]) if x["id"]==token]
        candidates=exact or self.ru.get(token.casefold(),[])
        unique={x["label"] for x in candidates}
        return candidates[0] if len(unique)==1 and candidates else None


class Join:
    def __init__(self,graph:T,tasks:T,native:T,vendor:T,src:Sources,datasets:list[T],vertices:T):
        self.N={n["id"]:n for n in graph["nodes"]};self.A=C.defaultdict(list);self.B=C.defaultdict(list)
        for e in graph["edges"]:
            self.A[e[0]].append(e);self.B[e[1]].append(e)
        self.tasks=tasks;self.native=native;self.vendor=vendor;self.src=src
        self.profile_classes=C.defaultdict(set)
        self.locations=C.defaultdict(list);self.native_story=C.defaultdict(list);self.native_logic=C.defaultdict(list)
        self.numeric=C.defaultdict(list)
        for n in self.N.values():
            if n["kind"]=="profile" and n.get("definitions") and n.get("fields",{}).get("class"):
                self.profile_classes[n["fields"]["class"]].add(n["id"])
        for n in native["native_npc_profiles"]:
            profile,proofs=self.native_profile(n)
            if profile:
                self.locations[profile].append((n,proofs))
            if n.get("story_number") is not None:self.native_story[n["story_number"]].append((n,profile,proofs))
            for _,k,v in n.get("logic",[]):
                if k=="cfg":self.native_logic["configs/"+v.replace("\\","/")].append((n,profile,proofs))
        for r in vendor["numeric"].values():self.numeric["task:"+r["xml_template_id"]].append(r)
        self.names={}
        self.location_cache={}
        self.dynamic_by_profile=C.defaultdict(list)
        self.dynamic_by_story=C.defaultdict(list)
        # Dynamic points are exact literal source anchors, never the object's
        # runtime position. Validate all source hashes and vertex identity.
        checked_dynamic={}
        vertices_ok=src.graph_sha==vertices.get("graph_sha256")
        for dynamic in datasets:
            if not vertices_ok or src.graph_sha!=dynamic.get("game_graph_sha256"):
                src.warnings.append("Не совпадает game.graph для набора динамических точек NPC")
                continue
            dynamic_hashes=dynamic.get("source_sha256",{})
            record_groups=dynamic.get("dynamic_vendor_spawn",{}) or dynamic.get("dynamic_giver_spawn",{})
            for records in record_groups.values():
                for rec in records:
                    profile,proofs=self.native_profile({"npc_profile":key(rec["npc_profile"])})
                    if not profile:continue
                    if rec.get("profile") and key(rec["profile"])!=key(profile):continue
                    gv=rec.get("game_vertex")
                    if not isinstance(gv,int) or gv<0 or gv>=len(vertices.get("vertices",[])) or vertices["vertices"][gv]["level"]!=rec.get("level"):continue
                    dp=[]
                    anchors=[(rec["spawn_source"],rec["spawn_line"],"Авторское условное создание NPC"),
                             (rec["profile_source"],rec["profile_line"],"Секция NPC выбирает профиль")]
                    if "assignment_line" in rec:anchors.append((rec["spawn_source"],rec["assignment_line"],"Явное назначение Story ID"))
                    for rel,line,role in anchors:
                        want=dynamic_hashes.get(rel)
                        if rel not in checked_dynamic:
                            try:checked_dynamic[rel]=sha(src.get_path(rel))
                            except (OSError,ValueError):checked_dynamic[rel]=None
                        got=checked_dynamic[rel]
                        dp.append({"source":rel,"path":src.mapped(rel),"line":line,"relation":role,
                                   "verified":bool(want and got==want),"sha256":got})
                    if self.verified(proofs+dp):
                        self.dynamic_by_profile[profile].append((rec,proofs+dp))
                        if "story_number" in rec:self.dynamic_by_story[rec["story_number"]].append((rec,profile,proofs+dp))
                    else:
                        bad=sorted({p["source"] for p in dp if not p["verified"]})
                        warning="Источники динамической точки не сверены: "+", ".join(bad)
                        if bad and warning not in src.warnings:src.warnings.append(warning)
        self.legacy_parent_map={}
        if src.check("scripts/task_manager.script"):
            text=src.text("scripts/task_manager.script")
            # Explicit story_by_parent table, not a heuristic profile-name map.
            m=re.search(r"\bstory_by_parent\s*=\s*\{(.*?)\}",text,re.S)
            if m:
                self.legacy_parent_map={k:int(n) for k,n in re.findall(r"([A-Za-z_][\w]*)\s*=\s*(\d+)",m[1])}
                if not self.legacy_parent_map:
                    self.legacy_parent_map={k:int(n) for k,n in re.findall(r'\[\s*["\']([^"\']+)["\']\s*\]\s*=\s*(\d+)',m[1])}
    def proof(self,e:list,role:str|None=None)->T:
        return self.src.proof(e[3],e[4],role or e[2])
    def definition(self,ident:str,role:str)->list[T]:
        return [self.src.proof(p,l,role) for p,l in self.N.get(ident,{}).get("definitions",[])]
    def verified(self,proofs:list[T])->bool:
        return bool(proofs) and all(p["verified"] for p in proofs)
    def native_profile(self,rec:T)->tuple[str|None,list[T]]:
        specific=rec.get("specific_profile")
        if specific and "profile:"+specific in self.N:
            profile="profile:"+specific
            proofs=self.definition(profile,"Точный specific_character")
            return (profile,proofs) if self.verified(proofs) else (None,proofs)
        npc=rec.get("npc_profile")
        ident="npc_profile:"+str(npc);n=self.N.get(ident,{})
        if not n.get("definitions"):return None,[]
        proofs=self.definition(ident,"Определение character NPC")
        direct=[e for e in self.A[ident] if e[2]=="selects_profile"]
        targets={e[1] for e in direct}
        if len(targets)==1:
            profile=next(iter(targets))
            proofs += [self.proof(e,"Явный выбор specific_character") for e in direct]
        elif not targets:
            cls=n.get("fields",{}).get("class");profiles=self.profile_classes.get(cls,set())
            if not cls or len(profiles)!=1:return None,proofs
            profile=next(iter(profiles))
        else:return None,proofs
        proofs+=self.definition(profile,"Единственный профиль класса NPC")
        return (profile,proofs) if self.verified(proofs) else (None,proofs)
    def profile_name(self,profile:str)->T:
        if profile in self.names:return self.names[profile]
        name_edges=[e for e in self.A[profile] if e[2]=="name_key"]
        values=[]
        for e in name_edges:
            proof=self.proof(e,"Ключ имени specific_character")
            loc=self.src.label(key(e[1]))
            if proof["verified"] and loc:
                values.append((loc["label"],[proof,loc]))
        labels={v[0] for v in values}
        if len(labels)==1:
            name=next(iter(labels));proofs=[p for v,pp in values if v==name for p in pp]
        else:
            name=None;proofs=[p for _,pp in values for p in pp]
        # Literal Russian names not captured by the original name_key regex.
        if not name and not values:
            for p,l in self.N.get(profile,{}).get("definitions",[]):
                proof=self.src.proof(p,l,"Определение specific_character")
                if not proof["verified"]:continue
                text=self.src.text(p)
                pattern=r'<specific_character\b[^>]*\bid\s*=\s*["\']'+re.escape(key(profile))+r'["\'][^>]*>(.*?)</specific_character>'
                m=re.search(pattern,text,re.S|re.I)
                if m:
                    v=re.search(r"<name[^>]*>(.*?)</name>",m[1],re.S|re.I)
                    if v:
                        literal=clean_text(v[1])
                        loc=self.src.label(literal)
                        if loc:name=loc["label"];proofs=[proof,loc]
                        elif re.search(r"[А-Яа-яЁё]",literal) and len(literal)<=120:name=literal;proofs=[proof]
                if name:break
        row={"profile":key(profile),"name":name,"nameEvidence":unique_proofs(proofs),
             "nameVerified":bool(name)}
        self.names[profile]=row
        return row
    def level_label(self,level:str)->T:
        loc=self.src.label(level)
        return {"id":level,"name":loc["label"] if loc else level,
                "nameEvidence":[loc] if loc else []}
    def location_rows(self,profile:str)->list[T]:
        if profile in self.location_cache:return self.location_cache[profile]
        places=C.defaultdict(list)
        if self.src.native_verified:
            for rec,proofs in self.locations.get(profile,[]):
                places[rec["level"]].append((rec,proofs))
        result=[]
        for level,items in sorted(places.items()):
            loc=self.level_label(level);loc["spawnRecords"]=[]
            for rec,proofs in items[:8]:
                cond=[v for _,k,v in rec.get("logic",[]) if k=="cond"]
                loc["spawnRecords"].append({"name":rec["name"],"packetOffset":hex(rec["packet_offset"]),"storyIds":rec.get("story_names",[]),
                                             "conditions":cond,"evidence":unique_proofs(proofs+[self.src.native_proof(rec["packet_offset"],"Авторская точка NPC в all.spawn")])})
            loc["count"]=len(items)
            loc["evidenceLimited"]=len(items)>8
            result.append(loc)
        for rec,proofs in self.dynamic_by_profile.get(profile,[]):
            loc=self.level_label(rec["level"])
            loc["dynamic"]=True
            loc["spawnRecords"]=[{"name":rec["section"],"packetOffset":rec["spawn_source"]+":"+str(rec.get("assignment_line",rec["spawn_line"])),
                                  "gameVertex":rec["game_vertex"],"conditions":["Условное создание NPC в авторском скрипте"],
                                  "evidence":unique_proofs(proofs)}]
            loc["count"]=1
            result.append(loc)
        result=merge_locations(result)
        self.location_cache[profile]=result
        return result
    def conditions(self,idents:list[str])->list[T]:
        result=[]
        for ident in idents:
            for e in self.A[ident]:
                if e[2] not in {"requires_flag","requires_absent_flag","precondition"}:continue
                p=self.proof(e,"Явное условие диалога")
                if p["verified"]:
                    result.append({"condition":("Есть поршень " if e[2]=="requires_flag" else
                                   "Нет поршня " if e[2]=="requires_absent_flag" else "Проверка функцией ")+key(e[1]),
                                   "evidence":p})
        return unique_conditions(result)
    def candidate(self,profile:str,kind:str,proofs:list[T],dialog:str|None=None,conditions=None,location_override=None)->T:
        verified=self.verified(proofs)
        n=self.profile_name(profile)
        return {"id":profile,"profile":key(profile),"name":n["name"] if verified else None,
                "nameEvidence":n["nameEvidence"] if verified else [],
                "kind":kind,"verified":verified,"dialog":key(dialog) if dialog else None,
                "locations":(location_override if location_override is not None else self.location_rows(profile)) if verified else [],
                "conditions":conditions or [],"evidence":unique_proofs(proofs)}
    def dialog_paths(self,producer:str)->list[tuple[str,str,list[T],list[str]]]:
        # Only exact has_phrase/action reverse edges. Callback reachability is
        # marked a separate candidate path, not equated with a direct phrase flag.
        n=self.N.get(producer,{})
        contexts=[]
        if n.get("kind") in {"phrase","dialog"}:contexts.append((producer,"direct",[]))
        elif n.get("kind")=="callback":
            for e in self.B[producer]:
                if e[2]=="action" and self.N.get(e[0],{}).get("kind") in {"phrase","dialog"}:
                    contexts.append((e[0],"callback",[self.proof(e,"Действие диалога вызывает функцию")]))
        result=[]
        for item,kind,proofs in contexts:
            if self.N[item]["kind"]=="dialog":
                result.append((item,kind,proofs,[item]))
            else:
                for e in self.B[item]:
                    if e[2]=="has_phrase" and self.N.get(e[0],{}).get("kind")=="dialog":
                        result.append((e[0],kind,proofs+[self.proof(e,"Фраза принадлежит диалогу")],[e[0],item]))
        return result
    def producer_candidates(self,tid:str,t:T)->tuple[list[T],list[T]]:
        candidates=[];unresolved=[]
        for p in t.get("producers",[]):
            producer=p["source"];flag=p["trigger_flag"]
            start_edges=[e for e in self.B[tid] if e[0]==flag and e[2]=="starts_task"]
            give_edges=[e for e in self.B[flag] if e[0]==producer and e[2]=="gives_flag"]
            base=[self.proof(e,"Поршень запускает квест") for e in start_edges]+[self.proof(e,"Источник выдаёт стартовый поршень") for e in give_edges]
            if not start_edges or not give_edges:
                unresolved.append({"source":producer,"flag":flag,"reason":"Цепочка не полностью содержится в базовом графе"})
                continue
            found=False
            for dialog,kind,chain,contexts in self.dialog_paths(producer):
                for offer in self.B[dialog]:
                    if offer[2] not in {"offers_dialog","starts_dialog"}:continue
                    owner=offer[0];owner_kind=self.N.get(owner,{}).get("kind")
                    proofs=base+chain+[self.proof(offer,"NPC предлагает/начинает диалог")]
                    cond=self.conditions(contexts)
                    if owner_kind=="profile":
                        found=True
                        candidates.append(self.candidate(owner,kind,proofs+self.definition(owner,"Профиль NPC"),dialog,cond))
                    elif owner_kind=="logic_event":
                        rel=offer[3]
                        native_rows=self.native_logic.get(rel,[])
                        if not native_rows:
                            unresolved.append({"source":owner,"flag":flag,"reason":"Файл логики не привязан к конкретному NPC"})
                        for rec,profile,pp in native_rows:
                            if not profile:continue
                            found=True
                            loc=self.level_label(rec["level"])
                            conds=[v for _,k,v in rec.get("logic",[]) if k=="cond"]
                            loc["spawnRecords"]=[{"name":rec["name"],"packetOffset":hex(rec["packet_offset"]),"conditions":conds,
                                                  "evidence":[self.src.native_proof(rec["packet_offset"],"NPC привязан к cfg логики")]}]
                            loc["count"]=1
                            candidates.append(self.candidate(profile,"logic",proofs+pp+[self.src.native_proof(rec["packet_offset"],"Точный cfg NPC")],dialog,cond,[loc] if self.src.native_verified else []))
            if not found:
                unresolved.append({"source":producer,"flag":flag,"reason":"Нет доказанной связи источника с NPC"})
        return candidates,unresolved
    def vendor_candidates(self,tid:str)->tuple[list[T],list[T]]:
        rows=[];unresolved=[]
        numeric=self.numeric.get(tid,[])
        grouped=C.defaultdict(list)
        for r in numeric:grouped[r["vendor_story_number"]].append(r)
        script_ok=self.src.check("scripts/cycle_task.script")
        for vendor,items in sorted(grouped.items()):
            first=items[0];p,line=first["source"]
            proofs=[self.src.proof(p,line,"Числовой реестр заданий"),self.src.proof("scripts/cycle_task.script",233,"Выбор XML-шаблона"),self.src.proof("scripts/cycle_task.script","1086–1088","Story ID торговца по номеру строки")]
            conditions=[]
            seen=set()
            for item in items:
                value=item.get("fields",{}).get("condlist",["",0])
                if value[0] and value[0] not in seen:
                    seen.add(value[0])
                    conditions.append({"condition":value[0],"evidence":self.src.proof(item["source"][0],value[1],"Условие конкретного варианта задания")})
            conditions=[x for x in conditions if x["evidence"]["verified"]]
            exact=self.native_story.get(vendor,[])
            profiles={x[1] for x in exact}
            if len(profiles)==1 and None not in profiles and script_ok:
                profile=next(iter(profiles))
                pp=proofs+[p for rec,_,ps in exact for p in ps+[self.src.native_proof(rec["packet_offset"],"Story ID заказчика из all.spawn")]]
                row=self.candidate(profile,"vendor",pp,conditions=conditions[:12])
                row.update({"vendorStoryNumber":vendor,"variantCount":len(items),"conditionCount":len(conditions)})
                rows.append(row)
            elif not exact and self.dynamic_by_story.get(vendor) and script_ok:
                dynamic=self.dynamic_by_story[vendor]
                for profile in sorted({p for _,p,_ in dynamic}):
                    authored=[(rec,pp) for rec,p,pp in dynamic if p==profile]
                    pp=proofs+[proof for _,ps in authored for proof in ps]
                    locs=[]
                    for rec,ps in authored:
                        loc=self.level_label(rec["level"])
                        loc["dynamic"]=True
                        loc["spawnRecords"]=[{"name":rec["section"],"packetOffset":rec["spawn_source"]+":"+str(rec["assignment_line"]),
                                              "gameVertex":rec["game_vertex"],"conditions":["Условное создание NPC в авторском скрипте"],"evidence":unique_proofs(ps)}]
                        loc["count"]=1;locs.append(loc)
                    row=self.candidate(profile,"vendor",pp,conditions=conditions[:12],location_override=merge_locations(locs))
                    row.update({"vendorStoryNumber":vendor,"variantCount":len(items),"conditionCount":len(conditions),"dynamic":True})
                    rows.append(row)
            else:
                unresolved.append({"source":"vendor story "+str(vendor),"reason":"Выдача шаблона задана числовым реестром; конкретный профиль NPC не установлен","variantCount":len(items)})
        # Legacy task_manager requires exact listed parent mapping; not proof
        # that legacy manager is active at runtime.
        legacy=self.vendor["legacy"].get(key(tid))
        if legacy and legacy.get("listed_in_legacy_list"):
            field=legacy.get("fields",{}).get("parent")
            vendor=self.legacy_parent_map.get(field[0]) if field else None
            exact=self.native_story.get(vendor,[]) if vendor is not None else []
            profiles={x[1] for x in exact}
            if len(profiles)==1 and None not in profiles:
                profile=next(iter(profiles))
                proofs=[self.src.proof(legacy["source"][0],field[1],"Родитель в старом реестре"),
                        self.src.proof("scripts/task_manager.script","19–33","Явное соответствие parent/story ID"),
                        self.src.proof("scripts/task_manager.script","247–252","Проверка ID NPC в старом менеджере")]
                proofs += [p for rec,_,ps in exact for p in ps+[self.src.native_proof(rec["packet_offset"],"Story ID родителя")]]
                rows.append(self.candidate(profile,"legacy",proofs))
            elif field:
                unresolved.append({"source":"legacy parent "+str(field[0]),"reason":"Точное имя заказчика старого реестра не установлено"})
        return rows,unresolved
    def row(self,tid:str,t:T)->T:
        candidates,unresolved=self.producer_candidates(tid,t)
        vendor,vu=self.vendor_candidates(tid);candidates+=vendor;unresolved+=vu
        # Merge same profile and path type, not same localized name.
        merged={}
        for c in candidates:
            k=(c["id"],c["kind"],c["verified"])
            if k not in merged:merged[k]=c
            else:
                old=merged[k]
                old["evidence"]=unique_proofs(old["evidence"]+c["evidence"])
                old["conditions"]=unique_conditions(old["conditions"]+c["conditions"])
                old["locations"]=merge_locations(old["locations"]+c["locations"])
                if old["dialog"]!=c["dialog"]:
                    old["alternativeDialogs"]=sorted(set(old.get("alternativeDialogs",[])+[v for v in (old["dialog"],c["dialog"]) if v]))
        candidates=list(merged.values())
        exact=[c for c in candidates if c["verified"] and c["kind"]=="direct"]
        vendor_exact=[c for c in candidates if c["verified"] and c["kind"]=="vendor"]
        possible=[c for c in candidates if c["verified"] and c["kind"] in {"logic","callback","legacy"}]
        selected=exact or vendor_exact or possible or []
        all_profiles={c["id"] for c in candidates if c["verified"]}
        unexplained=len(unresolved)+sum(not c["verified"] for c in candidates)
        if exact:
            cls="direct_unique" if len(all_profiles)==1 and not unexplained else "direct_partial" if len(all_profiles)==1 else "multiple"
            prefix="" if cls=="direct_unique" else "Среди подтверждённых связей: " if cls=="direct_partial" else "Варианты: "
        elif vendor_exact:
            cls="vendor_template"
            prefix="Шаблон циклической выдачи: "
        elif possible:
            cls="possible"
            prefix="Возможный квестодатель (косвенная связь): "
        else:
            cls="unresolved"
            prefix=""
        profiles=sorted({c["profile"] for c in selected})
        label_profiles=C.defaultdict(set)
        for c in selected:
            label_profiles[c["name"] or "Русское имя не найдено"].add(c["profile"])
        labels=[name+(f" ({len(ids)} профиля)" if len(ids)>1 else "") for name,ids in label_profiles.items()]
        giver=(prefix+"; ".join(labels[:8])+ (f"; ещё {len(labels)-8}" if len(labels)>8 else "")) if labels else "Квестодатель не установлен по проверенным источникам"
        if cls=="direct_partial":
            giver+="; есть ещё неразрешённые или неподтверждённые варианты запуска"
        locs=merge_locations([l for c in selected for l in c["locations"]])
        loc_summary="; ".join(l["name"] if l.get("nameEvidence") else "Русское название локации не найдено" for l in locs[:8]) if locs else "Не подтверждена"
        if locs and any(not c["locations"] for c in selected):loc_summary+="; не все варианты имеют подтверждённую точку"
        if locs:loc_summary+=" — авторская точка/условный динамический спавн, не текущая позиция NPC"
        task_source=self.src.proof(t["source"][0],t["source"][1],"Определение задания")
        # Only current, verified quest-definition/condition evidence displayed as fact.
        conditions=unique_conditions([x for c in selected for x in c["conditions"]])
        start_proofs=[]
        for flag in t.get("start_flags",[]):
            for e in self.B[tid]:
                if e[0]==flag and e[2]=="starts_task":
                    p=self.proof(e,"Стартовый поршень")
                    if p["verified"]:start_proofs.append({"condition":key(flag),"evidence":p})
        # Distinguish objective targets explicitly; never used in selecting giver/location.
        target_locations=sorted(l for l,why in t.get("location_evidence",{}).items() if any("objective target" in x for x in why))
        target_locations=[self.level_label(l) for l in target_locations] if self.src.native_verified else []
        return {"status":cls,"giver":giver,"location":loc_summary,"rawProfiles":profiles,"rawLevels":[l["id"] for l in locs],"candidates":candidates,"unresolved":unresolved,
                "conditions":conditions,"startFlags":unique_conditions(start_proofs),"taskSource":task_source,
                "targetLocations":target_locations}


def unique_proofs(rows:list[T])->list[T]:
    out=[];seen=set()
    for r in rows:
        k=(r.get("path"),str(r.get("line")),r.get("relation"),r.get("label"))
        if k not in seen:out.append(r);seen.add(k)
    return out


def unique_conditions(rows:list[T])->list[T]:
    out=[];seen=set()
    for r in rows:
        p=r.get("evidence",{})
        k=(r.get("condition"),p.get("path"),str(p.get("line")))
        if k not in seen:out.append(r);seen.add(k)
    return out


def merge_locations(rows:list[T])->list[T]:
    out={}
    for r in rows:
        k=r["id"]
        if k not in out:
            out[k]={**r,"spawnRecords":list(r.get("spawnRecords",[]))}
        elif r.get("spawnRecords"):
            if r.get("dynamic"):out[k]["dynamic"]=True
            a=out[k].setdefault("spawnRecords",[])
            known={x.get("packetOffset") for x in a}
            a.extend(x for x in r["spawnRecords"] if x.get("packetOffset") not in known)
            out[k]["count"]=len(a)
    return list(out.values())


def source_hashes(root:Path)->T:
    return {f:sha(root/STORY/f) for f in STORY_FILES}


def load_or_build_quest_givers(root:Path,output:Path,dev:Path|None,stage_rel:str|None=None,stage:T|None=None)->T:
    root=root.resolve();output=output.resolve()
    cache=output/"data"/CACHE
    hashes=source_hashes(root)
    datasets=[]
    for filename in (DYNAMIC,DYNAMIC_GIVER):
        for dp in (output/"data"/filename,root/"guide"/"data"/filename):
            if dp.is_file():
                datasets.append(read_json(dp));hashes[filename]=sha(dp)
                hashes["graph_vertex_levels.json"]=sha(root/STORY/"graph_vertex_levels.json")
                break
    if not dev:
        for p in (cache,root/"guide"/"data"/CACHE):
            if p.is_file():
                j=read_json(p)
                if j.get("schema")==SCHEMA and j.get("sourceHashes")==hashes:
                    j["stageMatches"]=not stage_rel or j.get("stageSource")==stage_rel
                    if not j["stageMatches"]:
                        j["status"]="Статический кэш предыдущей сборки; требуется повторная сверка DEV"
                    return j
        return {"schema":SCHEMA,"status":"Нужна актуальная сверка DEV или подтверждённый кэш","tasks":{},"counts":{},"sourceHashes":hashes}
    dev=dev.resolve()
    if output.is_relative_to(dev):raise ValueError("Нельзя записывать кэш путеводителя в DEV")
    if not stage or not stage_rel:stage_rel,stage=latest_stage(root)
    graph,tasks,manifest,labels,native,vendor=[read_json(root/STORY/f) for f in STORY_FILES]
    tasks=tasks["tasks"]
    src=Sources(root,dev,stage_rel,stage,manifest,labels,native,vendor)
    vertices=read_json(root/STORY/"graph_vertex_levels.json") if datasets else {}
    join=Join(graph,tasks,native,vendor,src,datasets,vertices)
    result={tid:join.row(tid,t) for tid,t in sorted(tasks.items())}
    counts=dict(C.Counter(x["status"] for x in result.values()))
    counts["total"]=len(result)
    changed=[p for p,v in src.checks.items() if not v["ok"]]
    if changed:src.warnings.append("Исторический SHA не совпал: "+", ".join(changed)+"; соответствующие связи не считаются подтверждёнными")
    counts["with_verified_name"]=sum(any(c["verified"] and c["name"] for c in x["candidates"]) for x in result.values())
    counts["with_verified_giver_location"]=sum(any(c["verified"] and c["locations"] for c in x["candidates"]) for x in result.values())
    evidence={"fsgameSHA256":src.fsgame_sha,"systemSHA256":src.system_sha,"spawnSHA256":src.spawn_sha,
              "gameGraphSHA256":src.graph_sha,"nativeVerified":src.native_verified,
              "activeConfig":src.aliases["config"],"activeScripts":src.aliases["scripts"],
              "activeRegistrationPaths":len(src.active),"missingPreviouslyActive":src.active_unknown,
              "checkedSourcePaths":src.checks}
    payload={"schema":SCHEMA,"status":"Сверено по точным исходникам DEV; не runtime-доказательство",
             "scope":"Только источник стартового поршня -> диалог/явная логика/реестр -> NPC; цели не используются как квестодатели.",
             "sourceHashes":hashes,"stageSource":stage_rel,"stageMatches":True,"counts":counts,"warnings":src.warnings,
             "evidence":evidence,"tasks":result}
    cache.parent.mkdir(parents=True,exist_ok=True)
    tmp=cache.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(payload,ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8")
    tmp.replace(cache)
    print("Квестодатели: "+json.dumps(counts,ensure_ascii=False),file=sys.stderr)
    return payload


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root",type=Path,required=True)
    parser.add_argument("--output-dir",type=Path,required=True)
    parser.add_argument("--dev-root",type=Path,required=True)
    args=parser.parse_args()
    j=load_or_build_quest_givers(args.repo_root,args.output_dir,args.dev_root)
    print(json.dumps({"counts":j["counts"],"warnings":j["warnings"],"stageSource":j["stageSource"],
                      "nativeVerified":j["evidence"]["nativeVerified"],
                      "checkedSources":len(j["evidence"]["checkedSourcePaths"])},ensure_ascii=False))


if __name__=="__main__":main()
