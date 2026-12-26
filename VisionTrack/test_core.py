import unittest
from core import Detection, summarize, csv_report

class VisionTrackTests(unittest.TestCase):
    def test_count_and_tracks(self):
        rows = [Detection(1,"person",.9,3,0,0,10,20),
                Detection(2,"person",.8,3,1,0,12,20),
                Detection(2,"car",.7,4,30,20,50,60)]
        self.assertEqual(summarize(rows), {"observations":3, "classes":{"person":2,"car":1},"unique_tracks":2})
        self.assertIn(b"person", csv_report(rows))
    def test_empty(self):
        self.assertEqual(summarize([])["unique_tracks"], 0)
        self.assertTrue(csv_report([]).startswith(b"frame,label,confidence"))
if __name__ == "__main__":
    unittest.main()
