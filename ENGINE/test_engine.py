import copy
import unittest
from itertools import product
from engine import parity_residue, run, verify, verify_graph, verify_return, return_witness


class EngineTests(unittest.TestCase):
    def test_parity_cylinders(self):
        for k in range(1,9):
            residues = set()
            for bits in product((0,1),repeat=k):
                r = parity_residue(bits); residues.add(r)
                x = r+(1<<k)
                for b in bits:
                    self.assertEqual(x%2,b)
                    x = (3*x+1)//2 if b else x//2
            self.assertEqual(len(residues),1<<k)

    def test_report_and_tamper(self):
        report = run(3,2,3)
        verify(report)
        bad = copy.deepcopy(report); bad["graph"].pop()
        with self.assertRaises(ValueError): verify(bad)
        bad = copy.deepcopy(report); bad["source_sha256"] = "invalid"
        with self.assertRaises(ValueError): verify(bad)
        bad = copy.deepcopy(report); bad["decision"]["gate"] = "SOLVED"
        with self.assertRaises(ValueError): verify(bad)
        bad = copy.deepcopy(report); bad["actual"][0]["start"] = 1
        with self.assertRaises(ValueError): verify(bad)
        self.assertFalse(verify_graph(27,0,0,{"kind":"potential","values":[0]*27}))
        self.assertFalse(verify_graph(27,0,0,{"kind":"relaxed_cycle","walk":[[1,0]]}))

    def test_actual_returns(self):
        for h in range(4,13):
            for j in range(1,9):
                self.assertTrue(verify_return(return_witness(h,j)))

    def test_budgets(self):
        for args in [(6,4,8),(3,1,8),(3,3,33)]:
            with self.assertRaises(ValueError): run(*args)


if __name__ == "__main__":
    unittest.main()
