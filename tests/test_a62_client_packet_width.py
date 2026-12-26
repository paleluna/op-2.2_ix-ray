#!/usr/bin/env python3
"""Pure synthetic client ABI regression checks; never opens a game or save."""
from pathlib import Path
import importlib.util, os, struct, unittest

ROOT = Path(os.environ.get('A62_TEST_REPO', str(Path(__file__).resolve().parents[1])))
TOOL = Path(__file__).resolve().parents[1] / 'tools' / 'reverify_a62_scope_packet_v137.py'
s = importlib.util.spec_from_file_location('a62_v137_portable', TOOL)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)

# 32-byte weapon client tail: first 10 bytes are exact native save_data widths;
# remaining 22 opaque bytes are a synthetic placeholder, not a save extract.
def tail(packed, chamber, scope, flag, ammo_type, chamber_type):
    return struct.pack('<HiBBBB', packed, chamber, scope, flag, ammo_type, chamber_type) + bytes(22)

class A62ClientPacketWidth(unittest.TestCase):
    def test_exact_historical_source_correction_is_reversible(self):
        raw = (ROOT / m.HISTORICAL).read_bytes()
        corrected = m.exact_correction(raw)
        self.assertEqual(m.sha(raw), m.OLD_SHA)
        self.assertEqual(m.sha(corrected), m.CORRECTED_SHA)
        self.assertEqual(corrected.replace(m.NEW, m.OLD, 1), raw)
        # Fail closed on any future historical source mutation.
        with self.assertRaises(ValueError):
            m.exact_correction(raw + b'\n')

    def test_native_client_flag_nonzero_reveals_old_abi(self):
        p = tail(20, 0, 0, 1, 0, 0)
        expected = (20, 0, 0, 1, 0, 0)
        self.assertEqual(len(p), 32)
        self.assertNotEqual(struct.unpack_from('<HHBBBB', p), expected)
        self.assertEqual(struct.unpack_from('<HiBBBB', p), expected)
        self.assertEqual((p[5], p[7]), (0, 1))

    def test_zero_flag_control_can_hide_legacy_bug(self):
        p = tail(7, 0, 0, 0, 0, 0)
        expected = (7, 0, 0, 0, 0, 0)
        self.assertEqual(struct.unpack_from('<HHBBBB', p), expected)
        self.assertEqual(struct.unpack_from('<HiBBBB', p), expected)

    def test_corrected_parser_rejects_high_chamber_or_other_field_corruption(self):
        expected = (20, 0, 0, 1, 0, 0)
        p = tail(*expected)
        # Wrong old flag byte or changed scope/flag/ammunition/chamber type
        # MUST change the corrected full tuple, not silently fallback.
        for offset in range(2, 10):
            q = bytearray(p)
            q[offset] ^= 1
            self.assertNotEqual(struct.unpack_from('<HiBBBB', q), expected, offset)
        forged = bytearray(p)
        forged[5], forged[7] = 1, 0
        self.assertNotEqual(struct.unpack_from('<HiBBBB', forged), expected)

    def test_exact_corrected_offset_is_relative_to_variable_header(self):
        for hdr in (0, 13, 19, 127):
            p = bytes(hdr) + tail(20, 0, 0, 1, 0, 0)
            self.assertEqual(p[hdr + 7], 1)
            self.assertEqual(struct.unpack_from('<HiBBBB', p, hdr), (20, 0, 0, 1, 0, 0))
            self.assertNotEqual(p[hdr + 5], 1)

if __name__ == '__main__':
    unittest.main()
