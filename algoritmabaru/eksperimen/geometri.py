# Fit geometri papasan (tunggal dan ganda) tergrid, dipakai uji 07 dan 08.
import numpy as np
from scipy.signal import savgol_filter

W = 11

def res(Y): return Y - savgol_filter(Y, W, 2, axis=-1, mode="interp")

def passby_reg(t, t0, s): return -10 * np.log10(np.sqrt((t[None, :] - t0[:, None])**2 + s[:, None]**2))

def grids(t):
    n = len(t); lo, hi = t.min() - 0.2 * n, t.max() + 0.2 * n
    def mk(nt, ns):
        T0, S = np.meshgrid(np.linspace(lo, hi, nt), np.geomspace(0.5, 3 * n, ns)); return passby_reg(t, T0.ravel(), S.ravel())
    X1, X2 = mk(30, 15), mk(12, 6)
    X1 -= X1.mean(1, keepdims=True); X2 -= X2.mean(1, keepdims=True)
    I, J = np.triu_indices(len(X2), 1)
    return X1, X2, I, J

def fit_single(X1, Yc):
    Sxx = np.sum(X1**2, 1); Sxy = X1 @ Yc.T                     # (G, B)
    g = Sxy / Sxx[:, None]; gain = np.where((g >= 0.5) & (g <= 8), Sxy**2 / Sxx[:, None], -np.inf)
    k = np.argmax(gain, 0); ok = np.isfinite(gain[k, np.arange(Yc.shape[0])])
    return np.where(ok[:, None], g[k, np.arange(Yc.shape[0])][:, None] * X1[k], 0.0)

def fit_double(X2, I, J, Yc):
    S = X2 @ X2.T; b = X2 @ Yc.T                                 # (G2, G2), (G2, B)
    sii, sjj, sij = S[I, I][:, None], S[J, J][:, None], S[I, J][:, None]
    det = sii * sjj - sij**2
    with np.errstate(divide="ignore", invalid="ignore"):
        g1 = (sjj * b[I] - sij * b[J]) / det; g2 = (sii * b[J] - sij * b[I]) / det
    valid = (det > 1e-9 * sii * sjj) & (g1 >= 0) & (g2 >= 0) & (g1 <= 8) & (g2 <= 8)
    gain = np.where(valid, g1 * b[I] + g2 * b[J], -np.inf)
    k = np.argmax(gain, 0); cols = np.arange(Yc.shape[0]); ok = np.isfinite(gain[k, cols])
    F = g1[k, cols][:, None] * X2[I[k]] + g2[k, cols][:, None] * X2[J[k]]
    return np.where(ok[:, None], F, 0.0)

def rowcorr(a, b):
    a = a - a.mean(1, keepdims=True); b = b - b.mean(1, keepdims=True)
    den = np.sqrt(np.sum(a*a, 1) * np.sum(b*b, 1))
    return np.where(den > 1e-12, np.sum(a*b, 1) / np.where(den > 1e-12, den, 1), 0.0)

# ---------- self-check ----------
_t = np.arange(1.0, 41.0); _G = grids(_t)
_y = 2.5 * passby_reg(_t, np.array([20.0]), np.array([3.0]))[0]; _yc = (_y - _y.mean())[None, :]
assert np.max(np.abs(fit_single(_G[0], _yc)[0] - _yc[0])) < 1.0          # grid kasar: galat < 1 dB
_y2 = _y + 2.0 * passby_reg(_t, np.array([5.0]), np.array([2.0]))[0]; _y2c = (_y2 - _y2.mean())[None, :]
assert np.sum((fit_double(*_G[1:], _y2c)[0] - _y2c[0])**2) < np.sum((fit_single(_G[0], _y2c)[0] - _y2c[0])**2)
assert abs(rowcorr(np.array([[1.0, 2, 3]]), np.array([[2.0, 4, 6]]))[0] - 1) < 1e-12

