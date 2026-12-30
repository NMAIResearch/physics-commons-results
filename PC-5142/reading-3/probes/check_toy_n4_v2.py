import numpy as np
from run_step1_v2 import analyze_matroid, eval_F_J, track_homotopy, proj_min_form
from run_step1_v3 import generate_start_system_inv

H_toy = np.array([
    [1,  1,  2,  3],
    [1,  1, -1,  5],
    [2, -3,  1,  4],
    [3,  2, -2,  1],
], dtype=complex)
info = analyze_matroid(H_toy)
print("Toy n=4:", {k: v for k, v in info.items() if k != "w0_points"})
for i, (F_p, p, d, cp) in enumerate(info["w0_points"]):
    print(f"  w0[{i}]: F={F_p}, |cp|={abs(cp):.4f}")

A0, Z0 = generate_start_system_inv(4, seed=55)
Hs = H_toy.conj().T
rng = np.random.default_rng(7)
w_plus = np.array([1.0, 1.0, 1.0, -7.0, 1.0, 1.0, 1.0, 1.0], dtype=complex)
w_target = np.array([1.0]*4 + [-1.0]*4, dtype=complex)
alpha = rng.normal(size=8); alpha -= np.mean(alpha)
w_eps = w_target + 3e-2 * np.exp(0.4j) * alpha
Z1, _, done1, _ = track_homotopy(Z0, A0, w_plus, Hs, w_eps, gamma_A=np.exp(0.9j), gamma_w=np.exp(1.7j), s_max=1.0-1e-6)
min_f1, _ = proj_min_form(Z1, Hs)
Z1_in = Z1[done1 & (min_f1 > 1e-4)].copy()
for _ in range(12):
    F, J, _ = eval_F_J(Z1_in, Hs, w_eps)
    Z1_in += np.linalg.solve(J, -F[..., None])[..., 0]
F1, _, _ = eval_F_J(Z1_in, Hs, w_eps)
Z1_clean = Z1_in[np.linalg.norm(F1, axis=1) < 1e-9]
Z2, _, done2, _ = track_homotopy(Z1_clean, Hs, w_eps, Hs, w_target, s_max=1.0-1e-7)
min_f2, Zn2 = proj_min_form(Z2, Hs)
in_U = min_f2 > 1e-4
print(f"Stage 1 in_U={len(Z1_clean)} (B={info['B']}), Stage 2 in_U={int(np.sum(in_U))} (B-M={info['B']-info['M']}), left_U={int(np.sum(~in_U))}")
for q in Zn2[~in_U]:
    for i, (F_p, p_vec, d_star, cp) in enumerate(info["w0_points"]):
        dist_p = np.sqrt(max(0.0, 1.0 - abs(np.vdot(p_vec, q))**2))
        if dist_p < 1e-3:
            diff = q - np.vdot(p_vec, q) * p_vec; diff /= np.linalg.norm(diff)
            dir_err = np.sqrt(max(0.0, 1.0 - abs(np.vdot(d_star, diff))**2))
            print(f"  Leaving path -> w0[{i}]: dist_p={dist_p:.2e}, dir_err_to_d*={dir_err:.2e}")
