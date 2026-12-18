import sys, unittest, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from framezero import validate,maxima
class CoreTest(unittest.TestCase):
    def test_valid(self):
        validate(json.loads((Path(__file__).resolve().parents[1]/'projects/demo.json').read_text()))
    def test_bad_duration(self):
        with self.assertRaises(ValueError):validate({'fps':60,'width':1080,'height':1920,'duration_frames':10,'scenes':[{'id':'x','start':0,'end':8}]})
    def test_peaks(self):
        self.assertEqual(maxima([0,5,0,3,0,9,0],2,3),[1,5])
    def test_gap(self):
        with self.assertRaises(ValueError):validate({'fps':60,'width':1080,'height':1920,'duration_frames':10,'scenes':[{'id':'x','start':1,'end':10}]})
