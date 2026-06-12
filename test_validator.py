import unittest
from validator import check_digit, check_length, check_lowercase, check_no_spaces, check_special, check_uppercase

class test_validator(unittest.TestCase):
    def test_check_digit(self):
        self.assertTrue(check_digit("fsd33"))
        self.assertFalse(check_digit("fdsfdsf"))
    def test_check_length(self):
        self.assertTrue(check_length("gfdgr4443##gff!"))
        self.assertTrue(check_length("gfdgr4443##g"))
        self.assertFalse(check_length("gfdgr4443##"))
        self.assertFalse(check_length("dfsdf"))
    def test_check_lowercase(self):
        self.assertTrue(check_lowercase("hJTNBBF"))
        self.assertFalse(check_lowercase("MJUTRBS"))
    def test_check_no_spaces(self):
        self.assertTrue(check_no_spaces("fdshYnyn56##@"))
        self.assertFalse(check_no_spaces("fJdg jhg7 "))
    def test_check_special(self):
        self.assertTrue(check_special("gfdgnngD%33"))
        self.assertFalse(check_special("nbhHGFbxxaaA"))
    def test_check_uppercase(self):
        self.assertTrue(check_uppercase("GFDGJN444@"))
        self.assertFalse(check_uppercase("mnbv67^gg"))

if __name__ == "__main__":
    unittest.main()