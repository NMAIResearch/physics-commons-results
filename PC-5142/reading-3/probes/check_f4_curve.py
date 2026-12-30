import numpy as np
from run_step1_v2 import F4, eval_F_J

for a in [0.0, 0.7]:
    H = F4(a)
    Hs = H.conj().T
    w = np.array([1.0]*4 + [-1.0]*4, dtype=complex)
    # Curve z(t) = (1, t, -1, t) => in chart z_4 = 1, Z = (1/t, 1, -1/t)
    ts = [0.5 + 0.3j, 1e-2, 1e-4, 1e-6]
    max_res = 0.0
    for t in ts:
        Z = np.array([[1.0/t, 1.0, -1.0/t]], dtype=complex)
        F, J, _ = eval_F_J(Z, Hs, w)
        max_res = max(max_res, float(np.linalg.norm(F)))
    sv = np.linalg.svd(J[0], compute_uv=False)
    print(f"F4({a}): curve z(t)=(1,t,-1,t) max |dPhi|={max_res:.2e}, sv(J) at t=1e-6: {sv}")
