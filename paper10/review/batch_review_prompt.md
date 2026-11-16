You are a skeptical ML-theory referee and research strategist. No tools needed; <= 900 words.
We ran a batch of cheap CPU "anomaly hunt" experiments, each testing a common belief with a frozen prediction. Results:
X1 exact-score 1D diffusion mode weights: PF-ODE Euler and DDPM-ancestral DROP a 15%/5% minority mode at coarse N; VE reverse-SDE Euler-Maruyama INFLATES it (0.15 -> 0.44 at N=5, 0.24 at N=20; 5% mode -> 0.24 at N=10). Mechanism: EM injects variance a^2-b^2 vs exact b^2(a^2-b^2)/a^2. Two referees: real, novelty 2/5, ~15-25% of a median ICML paper as is.
X2 divergence-free circulation c*J*score added to exact PF-ODE (2D GMMs): always hurts (c=0 needs N=16 Heun steps; c=+-0.5 needs 24-48; c=2 blows up at N=8). NULL.
X3 classifier-free guidance with composite classes (2-component GMM per class, exact scores, RK4): true class confidence monotone non-decreasing in w in all checked (seed,class) pairs (largest decrease 0.0007). NULL.
X4 random features with identical kernels (phi = h1 + h2/2 +- h3/2): ensembled ridge test MSE identical to 3 decimals at d=8,16,32 (gap 1%,0%,0%); single-member gap <= 6.5%. NULL.
X5 depth vs low-rank bias in matrix sensing/completion: deeper is lower-rank or equal in every instance (0/20 seeds reversal); depth 3 completion more accurate. NULL.
X6 one-layer attention-only ICL linear regression: softmax 1.86x worse than linear attention on Gaussian; both near zero-predictor on Student-t3 covariates; attention entropy falls (2.83 -> ~2.0) as partial ICL emerges. NULL/known.
X7 batch size vs single-ReLU teacher alignment (tuned lr): batch 1 best (cos 0.9997, test 9e-6); full batch worst (cos 0.985, 5e-3). NULL.
X8 1-layer softmax ICL on y=sin(b.x): test MSE decreases monotonically with context n=8..96 (0.358 -> 0.141). NULL.
X9 sparse parity x1x2x3 with 5% distractor labels (MLP, GD): hidden-progress probe grows 36-119x before 0.8 T*, no flat-then-jump. NULL.
Questions:
(a) Is any NULL hiding a genuinely interesting anomaly or a protocol flaw that made it uninformative (be concrete)?
(b) Lesson: why did generic "test a folklore belief at toy scale" mostly return the belief? 
(c) Propose 6 sharper experiments for batch 2 (CPU, <=1 h each, math-leaning ML theory; no bio/chem; avoid the topics above and CLV/neural-operator, parallel ALS, parallel sampling, Muon, clipped SGD) where a positive result would contradict a SPECIFIC published theorem's extrapolation or reveal an exact identity/phase transition. For each: belief, protocol, falsifying number, P(surprise), why experts would care. Do not invent citations; say "folklore" if unsure.
