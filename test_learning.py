import unittest
from learning import sha,review,score_case
F={"probability":.8,"recorded_at":100,"deadline":200,"evidence":"prediction fixture","sha256":sha("prediction fixture")}
R={"outcome":True,"observed_at":150,"recorded_at":160,"evidence":"outcome fixture","sha256":sha("outcome fixture")}
class Tests(unittest.TestCase):
    def test_score(self):self.assertAlmostEqual(score_case(F,R,180)[1],.04)
    def test_pending(self):self.assertEqual(score_case(F,None,180)[0],"PENDING")
    def test_overdue(self):self.assertEqual(score_case(F,None,300)[0],"OVERDUE_UNKNOWN")
    def test_late(self):self.assertEqual(score_case(F,{**R,"observed_at":210,"recorded_at":220},300),("RECORDED_LATE",None))
    def test_tamper(self):self.assertEqual(score_case({**F,"evidence":"changed"},R,180)[0],"INVALID")
    def test_same_source(self):self.assertEqual(score_case(F,{**R,"evidence":F["evidence"],"sha256":F["sha256"]},180)[0],"INVALID")
    def test_chronology(self):self.assertEqual(score_case(F,{**R,"observed_at":90},180)[0],"INVALID")
    def test_probability(self):self.assertEqual(score_case({**F,"probability":1.1},R,180)[0],"INVALID")
    def test_duplicate(self):
        with self.assertRaises(ValueError):review([{"id":"a"},{"id":"a"}],180)
    def test_aggregate(self):
        r=review([{"id":"a","forecast":F,"result":R},{"id":"b","forecast":F}],180)
        self.assertEqual(r["scored"],1);self.assertFalse(r["automatic_actions"]);self.assertAlmostEqual(r["brier_score"],.04)
