# Addendum (frozen before running), 2026-11-16 KST: d=2 log-n test (referee-requested hardening)
H predicts that for d=2, nu=3/2 (s=5/2 > 1+d/2), the median risk grows like a + b*ln n.
Runs: torus.py d=2, kappa=3, nu=3/2, n in {250,500,1000,2000,4000,8000}, 32000 test points. Seeds 400+: 8 at n<=2000, 4 at n=4000, 3 at n=8000. Control: nu=1/2 at n in {500,8000}, 3 seeds.
- H-SUPPORTED if the OLS slope of the median vs ln n over 250..8000 is >= 0.15 AND median(8000) > median(1000) + 0.2.
- TEMPERED if |slope| < 0.08.
- Control nu=1/2: |slope| < 0.08.
Validity: relres < 1e-8 for every run used.
