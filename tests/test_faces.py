import tempfile
import unittest
from pathlib import Path
from face_editor import read_frames
from qdeck_theme_pack import check_layout, default_layout


class FaceTests(unittest.TestCase):
    def test_short_gif(self):
        # Two 1x1 frames with different palette indices.
        head = bytes.fromhex("47494638396101000100800000000000ffffff")
        frame = bytes.fromhex("2c0000000001000100000202")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"test.gif"
            path.write_bytes(head+frame+bytes.fromhex("440100")+frame+bytes.fromhex("4c01003b"))
            frames = read_frames(path,6)
            self.assertEqual(len(frames),2)
            self.assertNotEqual(frames[0],frames[1])
            layout = default_layout()
            layout["faces"]["Game"] = frames
            check_layout(layout)
            with self.assertRaises(ValueError):
                read_frames(path,1)
            for bad in [{"Game":frames*4},{"switch_off":frames},{"Game":["?"]},{"other":frames}]:
                with self.assertRaises(ValueError):
                    check_layout(dict(layout,faces=bad))

    def test_invalid_input(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"test.gif"
            path.write_bytes(b"not a gif")
            with self.assertRaises(ValueError):
                read_frames(path,6)
