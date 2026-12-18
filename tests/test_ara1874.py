import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from mountain_pass.core import analyze, demo_payload, demo_result, grafico_svg
from mountain_pass.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_demo_best_is_gentlest_open(self): self.assertEqual(demo_result()["best"],"Vale Fundo")
    def test_closed_flagged(self):
        r=demo_result(); self.assertIn("closed_pass",r["warnings"])
        self.assertEqual([i for i in r["items"] if i["name"]=="Crista Norte"][0]["verdict"],"closed")
    def test_snow_extra_raises_difficulty(self):
        p=demo_payload(); base=analyze(p)["items"][0]["score"]; p["snow_extra"]=40
        self.assertGreater(analyze(p)["items"][0]["score"],base)
    def test_highest_and_gradient(self):
        r=demo_result(); self.assertEqual(r["primary"],"3120 m"); self.assertTrue(r["secondary"].endswith("%"))
    def test_grafico_deterministic(self): self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("<svg",grafico_svg())
    def test_empty_payload(self): self.assertEqual(analyze({})["best"],"—")
class I18n(unittest.TestCase):
    def keys(self,code):
        m=re.search(code+r":\{([^}]*)\}",PAGE); return set(re.findall(r"(\w+):\"",m.group(1)))
    def test_three_dicts_same_keys(self):
        self.assertEqual(self.keys("en"),self.keys("pt")); self.assertEqual(self.keys("en"),self.keys("es"))
    def test_selector_default_and_storage(self):
        self.assertIn('data-lang="pt"',PAGE); self.assertIn("localStorage",PAGE); self.assertIn('||"en"',PAGE)
    def test_readmes_link_each_other(self):
        for f in ["README.md","README.pt-BR.md","README.es.md"]:
            with open(os.path.join(ROOT,f),encoding="utf-8") as fh: txt=fh.read()
            for other in ["README.md","README.pt-BR.md","README.es.md"]: self.assertIn(other,txt)
if __name__=="__main__": unittest.main()
