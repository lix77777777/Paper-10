Referee request (be skeptical, <= 600 words, no tools needed). Judge whether this toy finding is (1) real, (2) already known, (3) important enough to seed a top ML paper.

Setting: 1D target p0 = 0.85 N(-2,0.3^2) + 0.15 N(2,0.3^2). VE noising x_s = x0 + s*eps, EXACT closed-form score, EDM rho=7 schedule s_max=80 -> s_min=0.002 -> 0, N steps. Metric: fraction of samples with x>0 (true 0.15). 20000 samples x 5 seeds (SE ~0.001-0.002).
Measured (mean minority weight):
- PF-ODE Euler: N=5 0.070, 10 0.117, 20 0.137, 50 0.148, 500 0.153 (minority dropped at coarse N).
- PF-ODE Heun: N=5 0.163, 10..500 ~0.154.
- Reverse-SDE Euler-Maruyama x' = x + (a^2-b^2) score_a(x) + sqrt(a^2-b^2) z (= Song et al. VE "reverse diffusion" predictor): N=5 0.441, 10 0.335, 20 0.244, 50 0.187, 500 0.155 (minority INFLATED toward basin-volume split).
- Ancestral/DDPM-posterior step with the same denoiser D=x+a^2 score: x' = (b^2/a^2) x + (1-b^2/a^2) D + sqrt(b^2(a^2-b^2)/a^2) z: N=10 0.084, 20 0.111, 50 0.134, 200 0.148 (minority dropped).
Replications (new seeds): rare 5% mode at +-3, sd 0.2: EM N=10 0.241, 20 0.130, 50 0.077, 200 0.057; ancestral 0.017/0.028/0.039/0.048. Same sign pattern with unequal widths and with modes at +-1.
Our mechanism note: EM and ancestral steps have the SAME conditional mean; EM injects variance a^2-b^2 instead of b^2(a^2-b^2)/a^2, i.e. excess noise by factor a^2/b^2, acting like a temperature > 1 that flattens mode weights; ancestral/ODE under-noise and favour the majority.
Questions: Is this real or a bug-suspect? Is it known (e.g. noise/temperature scaling literature, EM weak-error expansions such as arXiv 2605.08392, Song et al. 2021 PC samplers)? On a scale where the median ICML accepted paper = 100%, what % could a paper built on this reach, and what would it need? End with one line: VERDICT: REAL/NOT-REAL; NOVELTY 1-5; PAPER% estimate.
