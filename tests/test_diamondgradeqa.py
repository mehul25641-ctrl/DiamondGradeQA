import unittest
from diamondgradeqa import audit, difference, COLORS

class GradeTests(unittest.TestCase):
    def test_grade_distance(self):
        self.assertEqual(difference("D","f",COLORS),2)
    def test_audit(self):
        data=[dict(sample_id="x",color_a="F",color_b="G",clarity_a="VS1",clarity_b="VS2")]
        self.assertEqual(audit(data)["rows"][0]["status"],"review")
    def test_exact(self):
        data=[dict(sample_id="x",color_a="D",color_b="D",clarity_a="IF",clarity_b="IF")]
        self.assertEqual(audit(data)["match"],1)
    def test_bad_and_duplicate(self):
        data=[dict(sample_id="x",color_a="X",color_b="Q",clarity_a="bad",clarity_b="IF"),dict(sample_id="x")]
        self.assertEqual(audit(data)["invalid"],2)
