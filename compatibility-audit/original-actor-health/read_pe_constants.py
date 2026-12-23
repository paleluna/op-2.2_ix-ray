import sys,struct,json
from pathlib import Path
b=Path(sys.argv[1]).read_bytes();pe=struct.unpack_from('<I',b,0x3c)[0];assert b[pe:pe+4]==b'PE\0\0';n=struct.unpack_from('<H',b,pe+6)[0];sz=struct.unpack_from('<H',b,pe+20)[0];sec=pe+24+sz
for addr in sys.argv[2:]:
 rva=int(addr,16)-0x180000000
 for i in range(n):
  off=sec+40*i;name=b[off:off+8].rstrip(b'\0');vs,va,rawsize,raw=struct.unpack_from('<IIII',b,off+8)
  if va<=rva<va+max(vs,rawsize):
   x=raw+rva-va;print(addr,name.decode(),hex(x),b[x:x+4].hex(),struct.unpack_from('<f',b,x)[0]);break
