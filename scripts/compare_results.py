from pathlib import Path
import numpy as np
import pandas as pd

def compare_results(reference, actual):
    """Compare the complete reference CSV inventory, never overwrite reference outputs."""
    reference, actual = Path(reference), Path(actual)
    folders = ('tables', 'diagnostics', 'data/processed')
    expected = {str(p.relative_to(reference)) for f in folders for p in (reference/f).glob('*.csv')}
    found = {str(p.relative_to(actual)) for f in folders for p in (actual/f).glob('*.csv')}
    if not expected:
        raise ValueError('Reference tables not found')
    pcs=['PC1','PC2','PC3','PC4']
    a0=pd.read_csv(reference/'tables/PCA_loadings.csv'); b0=pd.read_csv(actual/'tables/PCA_loadings.csv')
    signs=np.where((a0[pcs].to_numpy()*b0[pcs].to_numpy()).sum(0)<0,-1,1)
    rows=[]
    for key in sorted(expected|found):
        if key not in found or key not in expected:
            rows.append(dict(file=key,status='FAIL',detail='Inventory mismatch',max_abs_error=None)); continue
        a=pd.read_csv(reference/key); b=pd.read_csv(actual/key)
        if key=='tables/T14_python_R.csv' and 'value' not in b:
            rows.append(dict(file=key,status='SKIP',detail='R not executed',max_abs_error=None)); continue
        if key=='tables/python_R_multiple_HC3.csv' and 'beta_R' not in b:
            rows.append(dict(file=key,status='SKIP',detail='R not executed',max_abs_error=None)); continue
        if key in ['tables/PCA_loadings.csv','tables/PCA_scores.csv','tables/PCA_component_weights.csv','tables/PCA_variable_score_correlations.csv']:
            b[pcs]=b[pcs]*signs
        if list(a.columns)!=list(b.columns) or len(a)!=len(b):
            rows.append(dict(file=key,status='FAIL',detail='Schema mismatch',max_abs_error=None)); continue
        # Order of tied categorical frequencies can vary with pandas; align by keys.
        if key=='tables/categorical_frequencies.csv':
            a=a.sort_values(['variable','level']).reset_index(drop=True); b=b.sort_values(['variable','level']).reset_index(drop=True)
        bad=[]; mx=0.0
        for col in a:
            av,bv=a[col],b[col]; mask=av.notna()
            if not mask.equals(bv.notna()): bad.append(col+': missing'); continue
            if pd.api.types.is_numeric_dtype(av) and pd.api.types.is_numeric_dtype(bv) and not pd.api.types.is_bool_dtype(av):
                aa,bb=av[mask].to_numpy(float),bv[mask].to_numpy(float)
                if len(aa): mx=max(mx,float(np.max(np.abs(aa-bb))))
                # p-values require relative agreement, not an absolute threshold that rounds small p to zero.
                pcol=col in {'p','p_holm','p_hc3','p_ols','p_ref','breusch_pagan_p'}
                if key=='tables/T14_python_R.csv' and col in {'value','python'}:
                    is_p=a.metric.str.endswith('_p').to_numpy()[mask.to_numpy()]
                    ok=np.allclose(aa[is_p],bb[is_p],rtol=1e-6,atol=1e-100) and np.allclose(aa[~is_p],bb[~is_p],rtol=1e-7,atol=1e-8)
                else:
                    ok=np.allclose(aa,bb,rtol=1e-6 if pcol else 1e-7,atol=1e-100 if pcol else 1e-8)
                if not ok: bad.append(col)
            elif not np.array_equal(av[mask].astype(str),bv[mask].astype(str)): bad.append(col)
        rows.append(dict(file=key,status='FAIL' if bad else 'PASS',detail='; '.join(bad),max_abs_error=mx))
    return pd.DataFrame(rows)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(); parser.add_argument('actual'); parser.add_argument('--reference',default=str(Path(__file__).resolve().parents[1]/'outputs')); args=parser.parse_args()
    report=compare_results(args.reference,args.actual); print(report.to_string(index=False)); print(report.status.value_counts().to_dict()); raise SystemExit(1 if (report.status=='FAIL').any() else 2 if (report.status=='SKIP').any() else 0)
