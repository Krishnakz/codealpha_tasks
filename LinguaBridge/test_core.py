import unittest
from core import translate,validate,MAX_CHARS

class LinguaTests(unittest.TestCase):
    def test_provider_adapter(self):
        calls=[]
        def fake(text,src,dst):
            calls.append((text,src,dst))
            return "வணக்கம்"
        self.assertEqual(translate(" hello ","en","ta",fake),"வணக்கம்")
        self.assertEqual(calls,[("hello","en","ta")])
    def test_same_language(self):
        self.assertEqual(translate(" hello ","en","en"),"hello")
    def test_invalid(self):
        for args in [("","en","ta"),("x"*(MAX_CHARS+1),"en","ta"),("hello","en","xx")]:
            with self.assertRaises(ValueError):
                validate(*args)
    def test_empty_response(self):
        with self.assertRaises(RuntimeError):
            translate("hello","en","ta",lambda *args:"")
if __name__=="__main__":
    unittest.main()
