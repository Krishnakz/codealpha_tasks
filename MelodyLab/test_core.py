import io
import unittest
import wave
from core import generate, midi_bytes, preview_wav, vlq, SCALES

class MelodyTests(unittest.TestCase):
    def test_seed_and_scale(self):
        a=generate("D dorian",2,19)
        self.assertEqual(a,generate("D dorian",2,19))
        self.assertEqual(sum(n.beats for n in a),8)
        self.assertTrue(all(n.pitch in SCALES["D dorian"] for n in a))
    def test_export(self):
        notes=generate(bars=1)
        self.assertTrue(midi_bytes(notes).startswith(b"MThd"))
        self.assertEqual(vlq(128),b"\x81\x00")
        with wave.open(io.BytesIO(preview_wav(notes,120))) as audio:
            self.assertEqual(audio.getnchannels(),1)
            self.assertAlmostEqual(audio.getnframes()/audio.getframerate(),2,places=2)
if __name__=="__main__":
    unittest.main()
