# T1. An exact exchange rate for binary mean estimation

## Model and proposition

Fix one source–context cell. The $n$ true labels $Y_i\in\{-1,1\}$ are independent with common mean $\mu$, where $|\mu|\le 1/\sqrt{2}$. Each noisy label is $Z_i=Y_iF_i$. The flips $F_i\in\{-1,1\}$ are independent of all labels and each other, with $P(F_i=1)=a>1/2$ and $b=2a-1$. A fixed set $V$ of $m\ge1$ items is verified, with both $Y_i$ and $Z_i$ observed. Verification can also be randomized independently of all labels and flips, conditioning on the selected set. The remaining $l=n-m$ items reveal only $Z_i$. Write $\rho=m/n$, $v=1-\mu^2$, and $u=1-b^2\mu^2$.

Let $0<d<b<h<1$ be fixed and known bounds. Set $W=\operatorname{clip}_{[d,h]}(2K/m-1)$, where $K=\sum_{i\in V}\mathbf{1}\{Y_i=Z_i\}$. For a supplied reliability $w$, the estimator is
$$
T_w=\frac{\sum_{i\in V}Y_i+w\sum_{i\notin V}Z_i}{D_w},\qquad D_w=m+lw^2.
$$
This is the unconstrained least-squares fit of clean labels to a mean and noisy labels to $w$ times that mean. The risk is $M=E[(T-\mu)^2]$ for a real-valued estimate. A verified-only sample mean on $k$ items has risk $v/k$, so inversion at positive risk gives a real-valued equivalent count $v/M$ and exchange rate $R=v/(mM)$.

**Proposition.** For both the oracle ($w=b$) and the plug-in ($w=W$), the finite-sample risk is
$$
M=E\left[\frac{mv+lw^2u+\mu^2l^2w^2(b-w)^2}{D_w^2}\right].
$$
For the plug-in, the expectation is a finite sum over $K\sim\operatorname{Bin}(m,(1+b)/2)$. The oracle rate strictly decreases with $\rho$ and satisfies
$$
R_{\mathrm{or}}=\frac{(1+x)^2}{1+cx},\qquad x=b^2(1-\rho)/\rho,\quad c=u/v,
\qquad \lim_{\rho\to0}\rho R_{\mathrm{or}}=b^2v/u.
$$
At $\mu=0$, the oracle equivalent count is exactly $m+lb^2$. If $m\to\infty$ and $m/n\to0$, the plug-in satisfies $\rho R_{\mathrm{plug}}\to b^2$ at $\mu=0$. For fixed $\mu\ne0$ along the same sequence,
$$
R_{\mathrm{plug}}\longrightarrow\frac{v b^2}{\mu^2(1-b^2)}.
$$
In finite samples the plug-in can have $R<1$ and can violate monotone decrease, even within the oracle monotonicity regime.

## Proof

1. For verified items, $F_i=Y_iZ_i$ is observable and independent of $Y_i$. Thus $K$ is independent of both sums used for estimation, which are mutually independent. Their means are $m\mu$ and $lb\mu$ and their variances are $mv$ and $lu$. Conditional on $w$, the bias is $\mu lw(b-w)/D_w$ and the variance is $(mv+lw^2u)/D_w^2$. Adding squared bias and averaging gives the risk formula. The squared term is the explicit calibration penalty at each weight. Calibration also changes the variance term, so the risk difference from the oracle need not equal the penalty alone.
2. Substituting $w=b$ gives the oracle formula. The restriction on $\mu$ ensures $1\le c\le2$. The derivative in $x$ is $(1+x)(2-c+cx)/(1+cx)^2>0$ for $x>0$. Since $x$ strictly decreases with $\rho$, this proves the oracle result, including the endpoint $R_{\mathrm{or}}(1)=1$. The leading term is $x/c$ as $x\to\infty$, which gives the limit of $\rho R_{\mathrm{or}}$. The raw rate diverges. The normalized rate $\rho R$ is the equivalent count divided by $n$. When $\mu=0$, $c=1$ and $R_{\mathrm{or}}=1+x$.
3. When $\mu=0$, the plug-in risk reduces to $E[1/D_W]$. As $m\to\infty$, $W\to b$ in probability by the law of large numbers and continuity of clipping. Along $\rho\to0$, $n/D_W=1/[\rho+(1-\rho)W^2]$ is bounded by $1/d^2$ and converges in probability to $1/b^2$. Its expectation therefore converges to $1/b^2$, giving $\rho R_{\mathrm{plug}}\to b^2$.
4. For fixed $\mu\ne0$, the conditional variance is at most $\max(v,u)/D_W\le\max(v,u)/(nd^2)$. After multiplication by $m$ it tends to zero. Let $U=2K/m-1$. Then $mE[(U-b)^2]=1-b^2$ and $E[(U-b)^4]=O(m^{-2})$. The latter follows by expanding the fourth power of a sum of independent centered bounded variables, since only fourth moments and products of pairs of second moments survive. Clipping only changes $U$ when $|U-b|\ge\delta=\min(b-d,h-b)>0$, and contracts distance to $b$. Hence
   $$
   0\le mE[(U-b)^2-(W-b)^2]\le m E[(U-b)^4]/\delta^2\to0.
   $$
   The coefficient $f_\rho(w)=(lw/D_w)^2$ converges uniformly to $1/w^2$ on $[d,h]$ and is bounded by $1/d^2$. The function $1/w^2$ is Lipschitz on this interval. Also $mE|W-b|^3\le m(E[(U-b)^2]E[(U-b)^4])^{1/2}=O(m^{-1/2})$. These facts give $mE[f_\rho(W)(W-b)^2]\to (1-b^2)/b^2$. Consequently $mM\to\mu^2(1-b^2)/b^2$, giving the stated rate. Here $\rho R_{\mathrm{plug}}\to0$ even though the estimator of $b$ is consistent.
5. Take $n=40$, $m=10$, $\mu=7/10$, $b=1/5$, and $[d,h]=[1/20,19/20]$. In the exact sum the $K=6$ and $K=7$ terms alone exceed $0.0125$ and $0.0123$, respectively, by direct substitution of $w=1/5$ and $w=2/5$. Adding the $K=5,8,9$ terms, which exceed $0.0102$, $0.0114$, and $0.0059$, respectively, gives $M>0.0523>v/m=0.051$. At $m=n$, $T_W$ equals the sample mean, so $R=1$. Together these budgets disprove monotone decrease for the plug-in.

## Monte Carlo check

Each row uses 100,000 independent replicates from the model's binomial sufficient statistics. The signed discrepancy compares the Monte Carlo MSE to the exact MSE in Monte Carlo standard errors. All nine rows agreed within 2.43 standard errors. The simulation is seeded and stores the full precision used for reporting. [CSV](../../results/theory_t1/check.csv) · [Resources](../../results/theory_t1/resources.txt) · [Script](../../scripts/theory_check.py)

| $n$ | $m$ | $\mu$ | $b$ | Oracle $R$ | Exact plug-in $R$ | MC plug-in $R$ | MSE discrepancy (SE) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 200 | 4 | 0 | .6 | 18.640 | 4.974 | 4.920 | 1.20 |
| 200 | 10 | 0 | .6 | 7.840 | 5.102 | 5.115 | −0.37 |
| 200 | 50 | 0 | .6 | 2.080 | 2.042 | 2.046 | −0.46 |
| 200 | 200 | 0 | .6 | 1.000 | 1.000 | 1.011 | −2.43 |
| 40 | 10 | .7 | .2 | 1.019 | .819 | .821 | −0.68 |
| 40 | 20 | .7 | .2 | 1.004 | .944 | .941 | 0.54 |
| 40 | 40 | .7 | .2 | 1.000 | 1.000 | .996 | 0.89 |
| 10000 | 100 | 0 | .6 | 36.640 | 34.692 | 34.532 | 0.97 |
| 10000 | 100 | .5 | .6 | 30.343 | 1.401 | 1.420 | −2.10 |

## Comparison with measured curves

- In E5 synthetic context noise at 40%, bge-base CA-EB falls from 5.30 to 2.72, 1.79, and 1.34 over $\rho=.02,.05,.10,.25$. The last interval is $[0.98,1.67]$. The declining oracle rate and the shrinking benefit from additional noisy labels resemble this trend. [E5 synthetic](../../results/q1_e5/synth_exchange_rates.csv)
- E5 BFCL CA-EB follows 2.79, 1.23, 0.69, and 0.36 on the same grid. The interval at .10 includes one and at .25 it is $[0.26,0.66]$. The plug-in counterexample gives one mechanism that can produce a rate below one. The BFCL curve alone cannot identify that mechanism. The earlier break-even study likewise reports losses at .25 and a large overprediction for confidence filtering from an information-count heuristic. [E5 BFCL](../../results/q1_e5/bfcl_exchange_rates.csv) · [Break-even study](../../results/breakeven.md)
- At round four of E3 synthetic context noise, CA-EB falls from 3.83 to 2.48, 1.81, and 1.37 on the same grid. Round-one Ctx-EB in that condition rises from 0.44 at .02 to 1.48 at .05, with broad intervals. Budget and calibration can move together, and monotonicity of the oracle is insufficient to predict every measured method curve. [E3](../../results/q1_e3/summary.md)

The experiments invert verified-only test accuracy, whereas this proposition inverts mean squared error. The model has one cell with independent symmetric flips, fixed population parameters, and verification independent of labels. The experiments involve multiple cells, learned representations, selection by confidence, or online refits. The comparison is qualitative. The curves do not estimate $b$ for this model or establish a causal role for calibration error.
