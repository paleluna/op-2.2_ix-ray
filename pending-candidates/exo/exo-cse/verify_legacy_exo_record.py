from pathlib import Path
import struct, hashlib, sys, json
p = Path(sys.argv[1]) if len(sys.argv)>1 else Path(r'D:\2. Games\2. InstalledGames\ОП-2.2. dev\gamedata\spawns\all.spawn')
out = Path(__file__).parent
b = p.read_bytes()
needle = b'\x01\x00outfit_lethalspeed_exo_m2\x00jup_outfit_1\x00'
i = b.index(needle)
assert i==0xae0f5
assert b.count(needle) == 1
chunk_id, chunk_size, payload_size = struct.unpack_from('<IIH',b,i-10)
assert (chunk_id,chunk_size,payload_size)==(0,147,145)
spawn = b[i:i+payload_size]
off=len(needle)
flags, version = struct.unpack_from('<HH',spawn,off+34)
assert (flags, version)==(0x21,118)
at=off+38
script, client_size=struct.unpack_from('<HH',spawn,at)
at+=4+client_size
spawn_id, size=struct.unpack_from('<HH',spawn,at)
at+=4
state=spawn[at:]
assert (script,client_size,spawn_id,size,len(state))==(7,0,2570,60,58)
assert state.endswith(struct.pack('<f',1.0))
end=i+payload_size
assert end==0xae186
up_chunk, up_chunk_size, up_size=struct.unpack_from('<IIH',b,end)
assert (up_chunk,up_chunk_size,up_size)==(1,6,4)
update=b[end+10:end+10+up_size]
assert update==b'\x00\x00\x00\xff'
# Header generated from exact original preplaced spawn and separate update chunk.
def arr(name,data):
    rows=['    '+', '.join('0x%02x'%x for x in data[k:k+16])+',' for k in range(0,len(data),16)]
    return 'static constexpr unsigned char '+name+'[] = {\n'+'\n'.join(rows)+'\n};\n'
head='// Exact original all.spawn jup_outfit_1, packet 0xae0f5. No game state writes.\n#pragma once\n'+arr('op22_old_exo_spawn',spawn)+arr('op22_old_exo_update',update)+arr('op22_old_exo_state',state)
(out/'legacy_exo_fixture_bytes.h').write_text(head,encoding='utf-8')
r={'all_spawn_sha256':hashlib.sha256(b).hexdigest(),'packet_offset_hex':hex(i),'version':version,'spawn_len':len(spawn),'state_len':len(state),'update_len':len(update),'spawn_sha256':hashlib.sha256(spawn).hexdigest(),'update_sha256':hashlib.sha256(update).hexdigest(),'state_sha256':hashlib.sha256(state).hexdigest()}
(out/'legacy_exo_fixture.json').write_text(json.dumps(r,indent=2),encoding='utf-8')
print(json.dumps(r,indent=2))
print('LEGACY_EXO_PACKET PASS: exact independent old v118 packet read; no battery tail')
