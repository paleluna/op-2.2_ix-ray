"""Synthetic game-event wire contract test; not an engine/runtime test.
Models only the field order confirmed in OP xrGame decompilation.
"""
import struct
import unittest
from pathlib import Path

PREFIX = bytes(range(28))  # opaque pre-existing serialized game event fields
TYPE_ROUNDTRIP = 8


def emit(sp, section, aim, kind, extra, statistic, first_id, last_id):
    p = bytearray(PREFIX)
    if sp:
        p += section.encode("ascii") + b"\0"
        p += struct.pack("<H", aim)
    p += struct.pack("<H", kind)
    if kind == TYPE_ROUNDTRIP:
        p += struct.pack("<I", extra)
    if statistic:
        p += struct.pack("<II", first_id, last_id)
    return bytes(p)


def decode(blob, sp, statistic):
    i = len(PREFIX)
    section, aim, kind, extra, first_id, last_id = "", 0, None, None, None, None
    if sp:
        end = blob.index(b"\0", i)
        section = blob[i:end].decode("ascii")
        i = end + 1
        aim, = struct.unpack_from("<H", blob, i); i += 2
    kind, = struct.unpack_from("<H", blob, i); i += 2
    if kind == TYPE_ROUNDTRIP:
        extra, = struct.unpack_from("<I", blob, i); i += 4
    if statistic:
        first_id, last_id = struct.unpack_from("<II", blob, i); i += 8
    assert i == len(blob), "unexpected trailing bytes"
    return section, aim, kind, extra, first_id, last_id


class Contract(unittest.TestCase):
    def test_sp_original_wire(self):
        # Oracle ordering from xrGame.dll FUN_180a7c920, independent of emitter.
        expected = PREFIX + b"sample_section\0" + b"\x01\0\x08\0\x12\x34\x56\x78" + b"\x11\x00\x00\x00\x22\x00\x00\x00"
        actual = emit(True,"sample_section",1,8,0x78563412,True,17,34)
        self.assertEqual(actual, expected)
        self.assertEqual(decode(actual,True,True),("sample_section",1,8,0x78563412,17,34))

    def test_sp_absent_metadata(self):
        actual = emit(True,"",0,2,None,False,None,None)
        self.assertEqual(actual, PREFIX+b"\0\0\0\x02\0")
        self.assertEqual(decode(actual,True,False),("",0,2,None,None,None))

    def test_mp_legacy_layout(self):
        # MP never writes section/aim, even if the in-memory event has metadata.
        actual = emit(False,"ignored",1,2,None,True,17,34)
        self.assertEqual(actual,PREFIX + struct.pack("<HII",2,17,34))
        self.assertEqual(decode(actual,False,True),("",0,2,None,17,34))

    def test_statistic_relay_updates_last_four_only(self):
        # xrServer.cpp:2776-2779 rewrites final SenderID.
        for sp in (False,True):
            original = emit(sp,"sample_section",1,8,12345,True,17,34)
            relayed = original[:-4] + struct.pack("<I",99)
            got = decode(relayed,sp,True)
            self.assertEqual(got[-2:],(17,99))
            self.assertEqual(got[0],"sample_section" if sp else "")
            self.assertEqual(got[3],12345)

    def test_staged_cpp_patch_has_order_and_guard(self):
        patch = Path(__file__).with_name("on_object_hit.patch").read_text(encoding="utf-8",errors="replace")
        self.assertIn("+\t\tPacket.r_stringZ(op22_ammo_section);\n \t\taim_bullet",patch)
        self.assertIn("+\t\tPacket.w_stringZ(op22_ammo_section.c_str() ? op22_ammo_section.c_str() : \"\");\n \t\tPacket.w_u16",patch)
        self.assertIn("+\t\t\tif (IsGameTypeSingle())",patch)
        self.assertIn("+\t\tHit.op22_ammo_section = E.bullet.op22_ammo_section;",patch)


if __name__ == "__main__":
    unittest.main(verbosity=2)
