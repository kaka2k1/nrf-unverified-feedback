"""Gold Loss Correction (Hendrycks et al., NeurIPS 2018) for a linear softmax learner.

1. fit a model on the untrusted labels (seed + unverified feedback) -> p~(y~|x)
2. C[i, :] = mean of p~(.|x) over trusted items with true label i  (trusted = seed + verified)
3. fit the final softmax regression with CE on trusted items and the forward-corrected loss
   -log((C^T softmax(Wx))_{y~}) on unverified items.
Objective follows sklearn's LogisticRegression: Creg * sum(losses) + 0.5 * ||W||^2 (bias unpenalised).
"""
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import issparse


def _softmax(Z):
    Z = Z - Z.max(1, keepdims=True)
    E = np.exp(Z)
    return E / E.sum(1, keepdims=True)


class SoftmaxReg:
    def __init__(self, K, Creg):
        self.K, self.Creg = K, Creg

    def fit(self, X, y, sw=None, Cmat=None, corrected=None, prior=None):
        """corrected: bool mask of rows using the forward-corrected loss with matrix Cmat (K x K, rows=true).
        prior: optional (W0, b0); the penalty becomes 0.5*||W - W0||^2 (L2-SP fine-tuning from a pretrained model)."""
        n, d = X.shape
        K = self.K
        sw = np.ones(n) if sw is None else np.asarray(sw, float)
        corrected = np.zeros(n, bool) if corrected is None else corrected
        Y = np.zeros((n, K))
        Y[np.arange(n), y] = 1.0
        W0 = np.zeros((d, K)) if prior is None else prior[0]

        def f(theta):
            W = theta[: d * K].reshape(d, K)
            b = theta[d * K:]
            Z = X @ W + b
            P = _softmax(Z)
            G = np.zeros_like(P)
            loss = 0.0
            cl = ~corrected
            if cl.any():
                loss += -(sw[cl] * np.log(P[cl, y[cl]] + 1e-12)).sum()
                G[cl] = sw[cl, None] * (P[cl] - Y[cl])
            if corrected.any():
                Pc = P[corrected]
                Q = Pc @ Cmat  # q_j = sum_i p_i C[i, j]
                yc = y[corrected]
                qy = Q[np.arange(len(yc)), yc] + 1e-12
                loss += -(sw[corrected] * np.log(qy)).sum()
                # d(-log qy)/dz_k = -(1/qy) * sum_i C[i,y] * p_i (delta_ik - p_k)
                cy = Cmat[:, yc].T  # (m, K): C[i, y]
                gp = -(cy / qy[:, None])  # d/dp_i
                G[corrected] = sw[corrected, None] * Pc * (gp - (gp * Pc).sum(1, keepdims=True))
            gW = self.Creg * (X.T @ G) + (W - W0)
            gb = self.Creg * G.sum(0)
            obj = self.Creg * loss + 0.5 * ((W - W0) ** 2).sum()
            return obj, np.r_[np.asarray(gW).ravel(), gb]

        theta0 = np.zeros(d * K + K) if prior is None else np.r_[prior[0].ravel(), prior[1]]
        r = minimize(f, theta0, jac=True, method="L-BFGS-B", options=dict(maxiter=3000))
        self.W = r.x[: d * K].reshape(d, K)
        self.b = r.x[d * K:]
        return self

    def predict_proba(self, X):
        return _softmax(np.asarray(X @ self.W) + self.b)

    def predict(self, X):
        return self.predict_proba(X).argmax(1)


def glc_fit(Xs, ys, Xa, obs, K, Creg):
    """Returns fitted SoftmaxReg. Xs/ys: trusted seed; Xa: adapt pool features; obs: observable view."""
    from scipy.sparse import vstack
    stack = (lambda a, b: vstack([a, b]).tocsr()) if issparse(Xs) else (lambda a, b: np.vstack([a, b]))
    ver = obs.verified.to_numpy().astype(bool)
    yv = obs.y_ver.to_numpy()
    yf = obs.y_fb.to_numpy()
    unv = ~ver
    # 1. untrusted model on feedback labels
    noisy = SoftmaxReg(K, Creg).fit(Xa[unv], yf[unv]) if unv.sum() > 0 else None
    # 2. corruption matrix from trusted items
    Xt, yt = stack(Xs, Xa[ver]), np.r_[ys, yv[ver]]
    C = np.full((K, K), 1.0 / K)
    if noisy is not None:
        Pt = noisy.predict_proba(Xt)
        for i in range(K):
            if (yt == i).any():
                C[i] = Pt[yt == i].mean(0)
    # 3. corrected fit
    X = stack(Xt, Xa[unv])
    y = np.r_[yt, yf[unv]]
    corr = np.r_[np.zeros(len(yt), bool), np.ones(unv.sum(), bool)]
    return SoftmaxReg(K, Creg).fit(X, y, Cmat=C, corrected=corr)


def ptft_fit(Xs, ys, Xa, obs, K, Creg):
    """Noisy pre-training then clean fine-tuning (L2-SP): fit on seed + all feedback labels (verified label where
    available), then refit on trusted items only with the penalty pulled toward the pre-trained weights."""
    from scipy.sparse import vstack
    stack = (lambda a, b: vstack([a, b]).tocsr()) if issparse(Xs) else (lambda a, b: np.vstack([a, b]))
    ver = obs.verified.to_numpy().astype(bool)
    y_all = np.where(ver, obs.y_ver.to_numpy(), obs.y_fb.to_numpy())
    pre = SoftmaxReg(K, Creg).fit(stack(Xs, Xa), np.r_[ys, y_all])
    Xt, yt = stack(Xs, Xa[ver]), np.r_[ys, obs.y_ver.to_numpy()[ver]]
    return SoftmaxReg(K, Creg).fit(Xt, yt, prior=(pre.W, pre.b))
