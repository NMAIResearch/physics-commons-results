import numpy as np
from run_step1_v2 import C6_bjorck, eval_F_J, track_homotopy, proj_min_form
from run_step1_v3 import generate_start_system_inv

H = C6_bjorck()
Hs = H.conj().T
A0, Z0 = generate_start_system_inv(6, seed=777)

for run_id, eps in [(1, 1e-3), (2, 1e-4)]:
    rng = np.random.default_rng(100 + run_id)
    w_plus = np.array([1.0]*5 + [-11.0] + [1.0]*6, dtype=complex)
    w_target = np.array([1.0]*6 + [-1.0]*6, dtype=complex)
    alpha = rng.normal(size=12); alpha -= np.mean(alpha)
    w_eps = w_target + eps * np.exp(0.7j) * alpha
    gA = np.exp(1j * rng.uniform(0.4, 2.5))
    gw = np.exp(1j * rng.uniform(0.4, 2.5))
    Z1, _, done1, _ = track_homotopy(Z0, A0, w_plus, Hs, w_eps, gamma_A=gA, gamma_w=gw, s_max=1.0-1e-6)
    min_f1, _ = proj_min_form(Z1, Hs)
    Z1_in = Z1[done1 & (min_f1 > 1e-4)].copy()
    for _ in range(12):
        F, J, _ = eval_F_J(Z1_in, Hs, w_eps)
        Z1_in += np.linalg.solve(J, -F[..., None])[..., 0]
    F1, _, _ = eval_F_J(Z1_in, Hs, w_eps)
    Z1_clean = Z1_in[np.linalg.norm(F1, axis=1) < 1e-9]
    Z2, _, done2, _ = track_homotopy(Z1_clean, Hs, w_eps, Hs, w_target, s_max=1.0-1e-8)
    _, Zn2 = proj_min_form(Z2, Hs)
    clusters = []
    used = np.zeros(len(Zn2), dtype=bool)
    for k in range(len(Zn2)):
        if used[k]: continue
        ov = np.abs(Zn2 @ Zn2[k].conj())
        dists = np.sqrt(np.maximum(0.0, 1.0 - ov**2))
        mem = np.where((~used) & (dists < 1e-3))[0]
        used[mem] = True
        clusters.append(mem)
    hist = {}
    for c in clusters:
        hist[len(c)] = hist.get(len(c), 0) + 1
    print(f"C6 run {run_id} (eps={eps}): stage1={len(Z1_clean)}, clusters={len(clusters)}, mult_hist={hist}")
    for c in clusters:
        if len(c) > 1:
            zc = np.mean(Z2[c], axis=0, keepdims=True)
            F, J, _ = eval_F_J(zc, Hs, w_target)
            sv = np.linalg.svd(J[0], compute_uv=False)
            print(f"  mult={len(c)}, |F|={np.linalg.norm(F):.2e}, sv(J)={[round(float(x), 4) for x in sv]}")
