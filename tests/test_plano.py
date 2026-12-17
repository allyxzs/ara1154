
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from plano_idosos.core import build_plan, demo, grafico
from plano_idosos.web import PAGINA
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestPlano(unittest.TestCase):
    def test_demo(self):
        d = demo()
        self.assertEqual(d["weekly"], [10, 13, 16, 19, 21, 24, 27, 30])
        self.assertEqual(d["milestones"], [4, 8])
    def test_gradual_monotonic(self):
        w = build_plan("steps", 100, 500, 5)["weekly"]
        self.assertEqual(w, sorted(w)); self.assertEqual(w[-1], 500)
    def test_single_week(self):
        self.assertEqual(build_plan("x", 1, 9, 1)["weekly"], [9])
    def test_grafico(self):
        self.assertEqual(grafico(), grafico()); self.assertIn("w8", grafico())
    def test_trilingue(self):
        for s in ["Senior Plan", "Plano de Idosos", "Plan para Mayores", "localStorage",
                  'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(s, PAGINA)
        for k in ["title","subtitle","demo","run","score","result","items","privacy",
                  "disclaimer","language","loading","error","footer"]:
            self.assertEqual(PAGINA.count(f'"{k}":'), 3, k)
    def test_readmes(self):
        en = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
        self.assertIn("README.pt-BR.md", en); self.assertIn("README.es.md", en)
        pt = open(os.path.join(ROOT, "README.pt-BR.md"), encoding="utf-8").read()
        es = open(os.path.join(ROOT, "README.es.md"), encoding="utf-8").read()
        self.assertIn("não substitui", pt); self.assertIn("no sustituye", es)

if __name__ == "__main__":
    unittest.main()
