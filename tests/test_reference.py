"""Lightweight checks of the packaged empirical evidence (not a full notebook run)."""
from pathlib import Path
import json, hashlib, unittest
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
class ReferenceTests(unittest.TestCase):
    def test_data(self):
        x=ROOT/'data/student-por.csv'
        self.assertEqual(hashlib.sha256(x.read_bytes()).hexdigest(),'a7594a11d7771c0efe1a740824e0e833da9c4cad07c39a9766a874575563fb3f')
        d=pd.read_csv(x,sep=';'); self.assertEqual(d.shape,(649,33)); self.assertEqual(int((d.G3==0).sum()),15)
        self.assertAlmostEqual(d.G3.mean(),11.906009244992296,places=10)
    def test_reference(self):
        s=json.loads((ROOT/'metadata/scientific_results_summary.json').read_text()); self.assertEqual(s['n'],649)
        self.assertAlmostEqual(s['mean_G3'],11.906009244992296,places=10)
        self.assertAlmostEqual(sum(s['PCA_variance_ratio']),1.0,places=10)
        p=pd.read_csv(ROOT/'outputs/tables/T09_primary_hypotheses.csv'); self.assertTrue(np.all((p.p_holm>0)&(p.p_holm<.05)))
    def test_reference_hashes(self):
        e=json.loads((ROOT/'metadata/reference_evidence.json').read_text()); self.assertEqual(len(e['reference_output_hashes']),48)
        for name,h in e['reference_output_hashes'].items(): self.assertEqual(hashlib.sha256((ROOT/'outputs'/name).read_bytes()).hexdigest(),h)
if __name__=='__main__': unittest.main()
