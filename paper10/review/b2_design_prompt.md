You are checking experiment protocols BEFORE they are frozen. No tools; <= 700 words. For each of Y1–Y5 below:
(1) Is the outcome already determined in advance by a known theorem or trivial argument (answer-fixed)? (2) Is there a protocol flaw that would make a "surprise" an artifact (numerics, unconverged training, wrong metric, wrong normalisation)? (3) One concrete fix, if needed, that keeps cost <= 1 CPU-hour. Say "OK" if fine. Be specific; no citations unless sure.
# Paper 10 batch 2 — "push one assumption past a theorem's boundary". Protocols + common-belief predictions.
Method: (i) reproduce the theorem's regime (baseline gate), (ii) freeze, (iii) push ONE assumption, measure gap.
Verdicts: SURPRISE-STRONG / SURPRISE-WEAK / NULL, decided only by the criteria below. Baseline numbers are recorded in section B before hashing.

## Y1 In-context regression with heavy-tailed covariates: softmax vs linear attention
Theorem regime: Zhang–Frei–Bartlett (JMLR 2024): trained linear self-attention on Gaussian linear-regression prompts converges to a one-step-GD predictor.
Model: tokens [x_i,y_i], query [x_q,0]; linear embed to 32; one attention layer (1 head) + residual; linear readout (no MLP, no PE). d=5, n=20, y=b.x+0.1 eps, b~N(0,I).
Adam 1e-3, batch 64, 6000 steps, 4 seeds. Test: 8000 prompts.
Baseline gate: Gaussian x, MSE training: linear-attention test MSE within 10% of the Monte-Carlo-optimal one-step-GD predictor gamma* x_q^T (1/n) sum y_i x_i (normalised by the zero-predictor MSE).
Push: x i.i.d. Student-t per coordinate (unit variance), nu in {10,5,3,2.5}; both models trained with Huber loss (delta=1) and, separately, MSE.
Metric: test median |error| (primary), mean Huber, MSE; zero predictor reported.
Belief prediction: linear attention beats softmax at every nu (Gaussian ranking persists).
STRONG: at nu=3 (Huber-trained), softmax median|err| <= 0.8 x linear in >= 3/4 seeds AND softmax median|err| <= 0.9 x zero-predictor's.
WEAK: same with 0.9 x linear, or at nu=2.5 only.

## Y2 Adam's stability constant eps and the implicit bias on separable data
Theorem regime: Zhang–Zou–Cao (NeurIPS 2024): Adam with eps=0, lr eta_t = eta0 (t+2)^(-a), converges in direction to the max-l_inf-margin classifier; their simulations claim eps=1e-8 behaves the same. Wang et al. (2022): any eps>0 -> asymptotically GD-like, max-l2-margin.
Data: 5 datasets (seeds 0-4), n=50, d=20, anisotropic Gaussian x, labels from a 3-sparse noisy teacher, kept only if separable and angle(w_inf, w_2) >= 30 deg (LP / SLSQP SVMs).
Full-batch Adam (0.9, 0.999, bias-corrected), float64, logistic loss in log-domain, w0=0, a=0.5.
Baseline gate (T=1e6, eta0=0.1): eps=0 Adam reaches rel l_inf margin >= 0.97 and angle(w, w_inf) <= 3 deg on 5/5; GD (same schedule) ends closer to w_2 than to w_inf on 5/5.
Push: eps in {1e-8, 1e-6, 1e-4}, eta0 in {0.1, 0.01}, T=1e6 (plus T=5e6 for eps=1e-8, eta0=0.1).
Metric: angle to w_inf and w_2, relative l_inf and l_2 normalised margins, first t with ||g||_inf < eps.
Belief prediction (Zhang et al.): eps=1e-8 ends within 5 deg of the eps=0 direction, rel l_inf margin >= 0.95.
STRONG: for eps=1e-8, eta0=0.1, T=1e6: angle to w_inf exceeds the eps=0 run's by >= 10 deg AND angle to w_2 is >= 10 deg smaller than the eps=0 run's, on >= 4/5 datasets.
WEAK: >= 5 deg drift (both angles) on >= 3/5 datasets, at any eta0 for eps=1e-8 (including T=5e6).

## Y3 SAM at practical rho vs the rho->0 theory (diagonal linear network)
Theorem regime: Wen–Ma–Li (ICLR 2023): as eta, rho -> 0, full-batch normalized SAM minimizes lambda_max(H) on the zero-loss manifold; 1-SAM (batch 1) minimizes tr(H).
Model: f(x) = <u*v, x>, square loss, n=4, d=8, Gaussian X, 2-sparse teacher; 6 problems (seeds 0-5); unbalanced Gaussian init.
On the manifold H's nonzero spectrum = spec((1/n) X diag(u^2+v^2) X^T); exact manifold minima of lambda_max (SDP) and tr (weighted l1 LP) via cvxpy.
Baseline gate: rho=0.01, eta=0.02, 2e7 steps: full-SAM final lambda (mean of last 20 log points) within 5% of lambda_min on >= 5/6; 1-SAM tr within 5% of tr_min on >= 5/6.
Push: rho in {0.02, 0.05, 0.1, 0.2}, eta=0.02, steps = max(2e6, 2e7 (0.01/rho)^2).
Belief prediction: for rho <= 0.05 full-SAM lambda within 10% of lambda_min and 1-SAM tr within 10% of tr_min.
STRONG: at rho=0.05 full-SAM lambda > 1.10 lambda_min on >= 4/6, OR 1-SAM ends nearer beta_lam than beta_tr on >= 4/6 (where they differ by > 0.3), OR lambda/lambda_min jumps by > 20% between consecutive rho values on >= 4/6.
WEAK: any of these on >= 2/6.

## Y4 Chizat–Bach max-margin at finite width
Theorem regime: Chizat & Bach (COLT 2020): infinite-width 2-layer ReLU nets trained by gradient flow on logistic loss converge (if they converge) to the F1 max-margin classifier.
Data: 2D inputs uniform in [-1,1]^2 plus a bias coordinate; labels sign(teacher - median), 4-neuron random ReLU teacher. F1 margin computed by LP over 16000 Fibonacci directions on S^2 (lower bound; 4000 vs 16000 agree within ~2%).
Training: small init (1e-3), logistic loss, time-reparametrised gradient flow: update = eta ||theta|| grad(L)/||grad(L)||, grad computed as grad L / L in log-domain, eta=1e-3, 50000 steps.
Metric: normalised margin min y f / sum |a_k| ||w_k|| divided by the LP margin; mean of the last 10 log points ("final") and best.
Baseline gate: n=8 (datasets 0-2), m=1000: final ratio >= 0.95 on 3/3.
Push: n=30, datasets 0-4, m in {20,100,1000,5000}, 2 seeds.
Belief prediction: ratio at m=5000 >= 0.95 and non-decreasing in m.
STRONG: median final ratio at m=5000 <= 0.90 AND |median(5000) - median(1000)| < 0.02 (no trend), with margin change < 1% over the last 20% of training.
WEAK: median final ratio at m=5000 <= 0.95.

## Y5 Does the kernel spectrum alone predict tempered overfitting in dimension 1?
Theorem regime: the eigenframework / deterministic-equivalent (Bordelon et al. 2020; Simon et al. 2021; used by Mallinar et al. 2022) predicts ridgeless excess risk for pure-noise targets: sigma^2 (E0 - 1), E0 = n / (n - sum (l_i/(l_i+k))^2), sum l_i/(l_i+k) = n. Derived/proved for Gaussian(-like) features.
Kernels on S^1: power-law spectra l_k = k^-alpha (alpha = 1.5, 2, 3; cos+sin multiplicity 2) and the Laplace kernel exp(-chord).
Baseline gate: Gaussian features with the same spectrum (20000 features), n in {250,500,1000}, 5 reps: measured/predicted within 5% for every kernel and n.
Push: the actual kernel on uniform points of S^1 (Fourier eigenfunctions), n in {250,500,1000,2000,4000}, 20 reps (n<=1000) / 6 reps.
Belief prediction: measured/predicted in [0.9, 1.1] at n >= 2000 for all 4 kernels.
STRONG: ratio outside [0.8, 1.25] at both n=2000 and 4000 for >= 2 kernels (SE-consistent), or a log-periodic oscillation in n of amplitude > 10%.
WEAK: ratio outside [0.9, 1.1] at n >= 2000 for >= 1 kernel.
