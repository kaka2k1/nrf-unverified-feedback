"""Numerical gradient check + sanity fit for nrf/glc.py (run on the remote host)."""
import numpy as np
from scipy.optimize import check_grad
from nrf.glc import SoftmaxReg
rng = np.random.default_rng(0)
n, d, K = 60, 5, 4
X = rng.normal(size=(n, d)); y = rng.integers(K, size=n)
C = rng.dirichlet(np.ones(K) * 3, size=K)
corr = rng.random(n) < .5
m = SoftmaxReg(K, 2.0)
captured = {}
orig = __import__("scipy.optimize", fromlist=["minimize"]).minimize
import nrf.glc as g
def spy(f, x0, **kw):
    captured["f"] = f
    return orig(f, x0, **kw)
g.minimize = spy
m.fit(X, y, Cmat=C, corrected=corr)
f = captured["f"]
th = rng.normal(size=d * K + K) * .3
err = check_grad(lambda t: f(t)[0], lambda t: f(t)[1], th)
print("grad err", err)
assert err < 1e-4 * max(1, np.abs(f(th)[1]).max()), err
# identity C must equal plain CE fit
a = SoftmaxReg(K, 2.0).fit(X, y).predict_proba(X)
b = SoftmaxReg(K, 2.0).fit(X, y, Cmat=np.eye(K), corrected=np.ones(n, bool)).predict_proba(X)
print("identity-C max diff", np.abs(a - b).max()); assert np.abs(a - b).max() < 1e-4
# L2-SP prior: gradient check, and a huge-penalty limit returns the prior
W0, b0 = rng.normal(size=(d, K)), rng.normal(size=K)
m.fit(X, y, prior=(W0, b0))
f = captured["f"]
err = check_grad(lambda t: f(t)[0], lambda t: f(t)[1], th)
print("prior grad err", err)
assert err < 1e-4 * max(1, np.abs(f(th)[1]).max()), err
tiny = SoftmaxReg(K, 1e-6).fit(X, y, prior=(W0, b0))
print("prior limit diff", np.abs(tiny.W - W0).max()); assert np.abs(tiny.W - W0).max() < 1e-3
print("GLC OK")
