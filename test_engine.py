import unittest
import networkx as nx
from engine import scenario,evaluate,policies,greedy
class Tests(unittest.TestCase):
    def test_graph(self):
        g=scenario(); self.assertTrue(nx.is_directed_acyclic_graph(g)); self.assertEqual(len(g),24)
    def test_risk(self):
        g=scenario(); a=evaluate(g); b=evaluate(g,list(g)); self.assertLessEqual(b[0],a[0]); self.assertEqual(a[0],evaluate(g)[0]); self.assertTrue(((a[2]>=0)&(a[2]<=1)).all())
    def test_budget(self):
        g=scenario(); self.assertTrue(all(len(set(v))==3 for v in policies(g,3).values())); self.assertEqual(len(set(greedy(g,3))),3)
if __name__=='__main__': unittest.main()
