from model import compare, source
import unittest


class TestModel(unittest.TestCase):
    def test_control(self):
        d = source()
        r = compare(d)
        assert len(r) == 4
        assert r.observed.sum() == d.Claims.sum()
        assert r.holders.sum() == d.Holders.sum()

    def test_holdout(self):
        d = source()
        expected = compare(d).loc[4,'expected']
        d.loc[d.District == 4,'Claims'] += 1
        self.assertAlmostEqual(compare(d).loc[4,'expected'],expected)

    def test_zero_exposure(self):
        d = source()
        d.loc[0,'Holders'] = 0
        with self.assertRaises(ValueError):
            compare(d)
