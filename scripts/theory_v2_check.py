"""Monte Carlo and finite-sum checks for docs/theory_v2.tex."""

import itertools
import json
import math
import os
from pathlib import Path
import resource

import numpy as np
from scipy.special import ndtr
from scipy.stats import binom, multinomial

REPS = 100_000
SEED = 20261125
CLIP = (0.08, 0.97)


def measurement(values, exact=None, limit=None, upper_bound=None):
    """Keep sampling error, approximation error and bound slack distinct."""
    observed = float(np.mean(values))
    se = float(np.std(values, ddof=1) / math.sqrt(len(values)))
    record = {"mc": observed, "mc_se": se}
    if exact is not None:
        exact = float(exact)
        error = observed - exact
        z = error / se if se > 1e-15 else 0.0
        if abs(error) > 5 * se + 1e-12:
            raise AssertionError((record, exact, z))
        record.update(exact=exact, abs_error=abs(error), abs_z=abs(z))
    if limit is not None:
        record.update(limit=float(limit), mc_minus_limit=observed - limit)
        if exact is not None:
            record["exact_minus_limit"] = exact - limit
    if upper_bound is not None:
        upper_bound = float(upper_bound)
        reference = exact if exact is not None else observed
        if reference > upper_bound + (0 if exact is not None else 5 * se) + 1e-12:
            raise AssertionError((record, upper_bound))
        record.update(upper_bound=upper_bound, bound_slack=upper_bound - reference)
    return record


def noisy_probs(p, b):
    return 1 / len(p) + b * (p - 1 / len(p))


def simplex_trace(p):
    return 1 - p @ p


def squared_error(counts, target):
    return np.sum((counts - target)**2, axis=-1)


def mse_cases(rng):
    m, l, concentration = 20, 80, 0.75
    b_critical = math.sqrt((2 * concentration - 1) / (concentration + l / m * (1 - concentration)))
    cases = []
    for k in (2, 3, 8):
        eta_critical = (1 - 1 / k) * (1 - b_critical)
        cases.extend((k, concentration, eta_critical + offset, eta_critical)
                     for offset in (-0.04, 0.0, 0.04))
    cases += [(3, 0.50, 2 / 3, None), (3, 0.50, 0.95, None),
              (5, 0.0, 0.40, None), (3, 0.50, 0.0, None)]
    rows = []
    for k, concentration, eta, eta_critical in cases:
        u = np.full(k, 1 / k)
        p = (1 - math.sqrt(concentration)) * u
        p[0] += math.sqrt(concentration)
        b = 1 - eta / (1 - 1 / k)
        q = noisy_probs(p, b)
        v, g = simplex_trace(p), simplex_trace(q)
        clean = rng.multinomial(m, p, size=REPS) - m * u
        noisy = rng.multinomial(l, q, size=REPS) - l * u
        baseline = v / m
        least_squares = (m * v + l * b**2 * g) / (m + l * b**2)**2
        optimal = v / (m + l * b**2 * v / g)
        ls = measurement(squared_error((clean + b * noisy) / (m + l * b**2), p - u),
                         exact=least_squares)
        opt = measurement(squared_error((clean + b * v / g * noisy) /
                                        (m + l * b**2 * v / g), p - u), exact=optimal)
        if eta_critical is not None:
            if abs(eta_critical - eta) < 1e-12:
                assert abs(baseline / least_squares - 1) < 1e-12
            else:
                assert np.sign(baseline / least_squares - 1) == np.sign(eta_critical - eta)
        assert optimal <= min(baseline, least_squares) + 1e-12
        rows.append({"case": f"K={k}, eta={eta:.5f}", "p": p.tolist(), "eta": eta,
                     "b": b, "m": m, "l": l, "informational_chance_eta": 1 - 1 / k,
                     "least_squares_break_even_eta": eta_critical,
                     "ls_rate": baseline / least_squares, "optimal_rate": baseline / optimal,
                     "ls_mse": ls, "optimal_mse": opt})
    return rows


def binary_error(m, l, p, b_num, b_den):
    """Integrate over the noisy binomial and count ties on an integer grid."""
    i = np.arange(m + 1)
    if not b_num or not l:
        losses = (2 * i < m) + 0.5 * (2 * i == m)
    else:
        # When b < 0 the same decision counts noisy class 2 with positive weight.
        b_num = abs(b_num)
        q = 0.5 + b_num / b_den * (p - 0.5)
        target = b_num * l - b_den * (2 * i - m)
        j, remainder = np.divmod(target, 2 * b_num)
        losses = binom.cdf(j - (remainder == 0), l, q)
        losses += 0.5 * (remainder == 0) * binom.pmf(j, l, q)
    return float(binom.pmf(i, m, p) @ losses)


def binary_inverse(n, p, error):
    """Interpolate at zero and odd clean budgets, extending flat to n if even."""
    k = np.arange(1, n + 1, 2)
    counts = np.r_[0, k]
    errors = np.r_[0.5, binom.cdf(k // 2, k, p)]
    if error < errors[-1] - 1e-12 or error > errors[0] + 1e-12:
        return None
    return float(np.interp(error, errors[::-1], counts[::-1]))


def bounds(p, information):
    gaps = p[0] - p[1:]
    terms = np.exp(-information * gaps**2 / 2)
    return min(1, sum(terms)), min(float(max(gaps)), gaps @ terms)


def binary_cases(rng):
    configs = [
        ("finite counterexample", 3, 1, 0.7, 1, 2, None),
        ("finite counterexample", 3, 3, 0.7, 1, 2, None),
        ("uninformative channel", 9, 3, 0.65, 0, 1, None),
        ("signed oracle channel", 11, 3, 0.65, -3, 5, None),
    ]
    configs += [("near-clean finite condition", 9, m, 0.7, 199, 200, None)
                for m in range(1, 10)]
    delta = 1.6
    configs += [("local alternative", n, round(n * rho), (1 + delta / math.sqrt(n)) / 2,
                 3, 5, delta) for n in (41, 401, 4001) for rho in (0.10, 0.35, 0.75)]
    rows = []
    for name, n, m, p, num, den, delta in configs:
        l, b = n - m, num / den
        clean = rng.binomial(m, p, REPS)
        noisy = rng.binomial(l, 0.5 + b * (p - 0.5), REPS)
        scores = den * (2 * clean - m) + num * (2 * noisy - l)
        errors = (scores < 0) + 0.5 * (scores == 0)
        exact = binary_error(m, l, p, num, den)
        equivalent = binary_inverse(n, p, exact)
        assert equivalent is not None
        equivalent_mc = binary_inverse(n, p, float(np.mean(errors)))
        information = m + l * b**2
        bound, regret_bound = bounds(np.array([p, 1 - p]), information)
        lower_count = binary_inverse(n, p, bound) if bound < 0.5 else 0
        assert lower_count is not None and lower_count <= equivalent + 1e-12
        limit = ndtr(-delta * math.sqrt(information / n)) if delta is not None else None
        row = {"case": name, "n": n, "m": m, "p_first": p, "b": b, "delta": delta,
               "rho": m / n, "accuracy_rate_exact": equivalent / m,
               "accuracy_rate_mc": equivalent_mc / m if equivalent_mc is not None else None,
               "accuracy_rate_certified_lower": lower_count / m,
               "hoeffding_rate": information / m,
               "mode_error": measurement(errors, exact=exact, limit=limit, upper_bound=bound),
               "test_regret": measurement((2 * p - 1) * errors,
                                          exact=(2 * p - 1) * exact, upper_bound=regret_bound)}
        if delta is not None:
            row["accuracy_rate_local_target"] = information / m
            row["accuracy_rate_exact_minus_local_target"] = (equivalent - information) / m
        if name == "near-clean finite condition":
            gap = (binary_error(n - 2, 0, p, num, den) - binary_error(n, 0, p, num, den)) / 2
            assert n * (1 - b) < 1 and n * (1 - b) * (p - 0.5) < gap
            assert n - 1 < equivalent <= n
        rows.append(row)
    near_clean = [r["accuracy_rate_exact"] for r in rows if r["case"] == "near-clean finite condition"]
    assert all(a > b for a, b in zip(near_clean, near_clean[1:]))
    assert abs(rows[0]["accuracy_rate_exact"] - 0.99) < 1e-12
    assert rows[1]["accuracy_rate_exact"] == 1
    return rows


def count_vectors(n, k):
    if k == 1:
        yield (n,)
        return
    for value in range(n + 1):
        for tail in count_vectors(n - value, k - 1):
            yield (value, *tail)


def decision_losses(scores, p):
    """Average over uniform tie-breaking conditional on each count vector."""
    tied = scores == np.max(scores, axis=-1, keepdims=True)
    tie_size = np.sum(tied, axis=-1)
    return 1 - tied[..., 0] / tie_size, (tied @ (p[0] - p)) / tie_size


def multiclass_exact(m, l, p, b_num, b_den):
    clean = np.array(list(count_vectors(m, len(p))))
    noisy = np.array(list(count_vectors(l, len(p))))
    mass = (multinomial.pmf(clean, m, p)[:, None] *
            multinomial.pmf(noisy, l, noisy_probs(p, b_num / b_den))[None, :])
    losses = decision_losses(b_den * clean[:, None, :] + b_num * noisy[None, :, :], p)
    return tuple(float(np.sum(mass * loss)) for loss in losses)


def multiclass_rates(m, n, p, regret_exact, regret_mc, regret_bound):
    raw_curve = np.array([p[0] - multiclass_exact(k, 0, p, 0, 1)[1] for k in range(n + 1)])
    assert np.all(np.diff(raw_curve) >= -1e-12)
    curve = np.maximum.accumulate(raw_curve)

    def inverse(accuracy):
        if accuracy < curve[0] - 1e-12 or accuracy > curve[-1] + 1e-12:
            return None
        accuracy = min(curve[-1], max(curve[0], accuracy))
        index = np.searchsorted(curve, accuracy)
        if index == 0:
            return 0.0
        return index - 1 + (accuracy - curve[index - 1]) / (curve[index] - curve[index - 1])

    exact = inverse(p[0] - regret_exact)
    estimate = inverse(p[0] - regret_mc)
    lower = inverse(max(curve[0], p[0] - regret_bound))
    assert exact is not None and lower is not None and lower <= exact + 1e-12
    return {"accuracy_rate_exact": exact / m,
            "accuracy_rate_mc": estimate / m if estimate is not None else None,
            "accuracy_rate_certified_lower": lower / m}


def multiclass_cases(rng):
    rows = []
    cases = [(7, 9, [0.55, 0.30, 0.15], 3, 5),
             (9, 12, [0.70, 0.20, 0.10], -1, 3),
             (12, 29, [0.45, 0.24, 0.14, 0.10, 0.07], 1, 2)]
    for m, l, p, num, den in cases:
        p = np.array(p)
        b = num / den
        exact = multiclass_exact(m, l, p, num, den) if len(p) == 3 else (None, None)
        clean = rng.multinomial(m, p, REPS)
        noisy = rng.multinomial(l, noisy_probs(p, b), REPS)
        errors, regrets = decision_losses(den * clean + num * noisy, p)
        information = m + l * b**2
        error_bound, regret_bound = bounds(p, information)
        row = {"case": f"K={len(p)}, b={b:.4f}", "m": m, "l": l, "p": p.tolist(),
               "b": b, "hoeffding_rate": information / m,
               "mode_error": measurement(errors, exact=exact[0], upper_bound=error_bound),
               "test_regret": measurement(regrets, exact=exact[1], upper_bound=regret_bound)}
        if exact[1] is not None:
            row.update(multiclass_rates(m, m + l, p, exact[1], row["test_regret"]["mc"], regret_bound))
        rows.append(row)
    return rows


def weight(successes, m, k, prior):
    alpha, beta = prior
    accuracy = (successes + alpha) / (m + alpha + beta)
    return np.clip((k * accuracy - 1) / (k - 1), *CLIP)


def conditional_terms(m, l, weights, b, v, noise_traces):
    denominator = m + sum(nu * w**2 for nu, w in zip(l, weights))
    noise = sum(nu * w**2 * u for nu, w, u in zip(l, weights, noise_traces))
    scale_bias = sum(nu * w * (bs - w) for nu, w, bs in zip(l, weights, b))
    return (m * v + noise) / denominator**2, scale_bias / denominator


def calibration_exact(m, l, p, b, prior):
    v = simplex_trace(p)
    noise_traces = [simplex_trace(noisy_probs(p, bs)) for bs in b]
    accuracy = 1 / len(p) + (1 - 1 / len(p)) * np.array(b)
    supports = [np.arange(ms + 1) for ms in m]
    probabilities = [binom.pmf(support, ms, a)
                     for support, ms, a in zip(supports, m, accuracy)]
    weights = [weight(count, ms, len(p), prior) for count, ms in zip(supports, m)]
    total_var = total_bias = total_bias2 = 0.0
    # Stream over the first S-1 axes rather than allocating the full grid.
    for indices in itertools.product(*(range(ms + 1) for ms in m[:-1])):
        mass = math.prod(prob[idx] for prob, idx in zip(probabilities, indices))
        if mass == 0:
            continue
        grid_weights = [w[idx] for w, idx in zip(weights, indices)] + [weights[-1]]
        var, bias = conditional_terms(sum(m), l, grid_weights, b, v, noise_traces)
        probabilities_row = probabilities[-1] * mass
        total_var += probabilities_row @ var
        total_bias += probabilities_row @ bias
        total_bias2 += probabilities_row @ bias**2
    return total_var, total_bias, total_bias2


def calibration_limit(p, b, rho, allocation, unverified_share):
    t = (1 - rho) * np.array(unverified_share)
    b = np.array(b)
    d = rho + t @ b**2
    a = 1 / len(p) + (1 - 1 / len(p)) * b
    tau2 = (len(p) / (len(p) - 1))**2 * a * (1 - a)
    noise_traces = np.array([simplex_trace(noisy_probs(p, bs)) for bs in b])
    sampling = rho * (rho * simplex_trace(p) + (t * b**2) @ noise_traces) / d**2
    calibration = np.sum((t * b / d)**2 * tau2 / allocation) * np.sum((p - 1 / len(p))**2)
    return float(sampling), float(calibration)


def calibration_case(rng, name, m, l, p, b, prior, limit_rho):
    p = np.array(p)
    v = simplex_trace(p)
    squared_signal = float(np.sum((p - 1 / len(p))**2))
    a = 1 / len(p) + (1 - 1 / len(p)) * np.array(b)
    weights = [weight(rng.binomial(ms, a_s, REPS), ms, len(p), prior) for ms, a_s in zip(m, a)]
    clean = rng.multinomial(sum(m), p, REPS) - sum(m) / len(p)
    q = [noisy_probs(p, bs) for bs in b]
    noisy = [rng.multinomial(nu, qs, REPS) - nu / len(p) for nu, qs in zip(l, q)]
    denominator = sum(m) + sum(nu * w**2 for nu, w in zip(l, weights))
    fitted = (clean + sum(w[:, None] * z for w, z in zip(weights, noisy))) / denominator[:, None]
    losses = squared_error(fitted, p - 1 / len(p))
    variance_by_draw, calibration_shift = conditional_terms(
        sum(m), l, weights, b, v, [simplex_trace(qs) for qs in q])
    var, bias, bias2 = calibration_exact(m, l, p, b, prior)
    m_total = sum(m)
    n_total = m_total + sum(l)
    mse = float(var + squared_signal * bias2)
    limit = calibration_limit(p, b, limit_rho, np.array(m) / m_total, np.array(l) / sum(l))
    # Use independent pairs to estimate Var(H) via E[(H-H')²]/2.
    paired_shifts = calibration_shift.reshape(-1, 2)
    calibration_variance = 0.5 * np.diff(paired_shifts, axis=1).ravel()**2 * squared_signal
    oracle = conditional_terms(m_total, l, b, b, v, [simplex_trace(qs) for qs in q])[0]
    row = {
        "case": name, "p": p.tolist(), "b": b, "verified_by_source": m, "unverified_by_source": l,
        "beta_prior": prior, "rho": m_total / n_total, "limit_rho": limit_rho,
        "baseline_mse": v / m_total, "oracle_rate": v / (m_total * oracle),
        "plugin_rate_exact": v / (m_total * mse),
        "plugin_rate_mc": v / (m_total * float(np.mean(losses))),
        "plugin_rate_limit": v / sum(limit) if sum(limit) > 0 else None,
        "m_times_mse": measurement(m_total * losses, exact=m_total * mse, limit=sum(limit)),
        "m_times_sampling": measurement(m_total * variance_by_draw, exact=m_total * var, limit=limit[0]),
        "m_times_calibration": measurement(m_total * squared_signal * calibration_shift**2,
                                           exact=m_total * squared_signal * bias2, limit=limit[1]),
        "calibration_variance": measurement(
            calibration_variance, exact=max(0, squared_signal * (bias2 - bias**2))),
        "squared_unconditional_bias_exact": float(squared_signal * bias**2),
    }
    if squared_signal == 0:
        d = limit_rho + (1 - limit_rho) * (np.array(l) @ np.array(b)**2) / sum(l)
        row["n_times_mse"] = measurement(n_total * losses, exact=n_total * mse, limit=v / d)
    return row, losses


def calibration_cases(rng):
    high = [0.75, 0.20, 0.05]
    low = [0.48, 0.34, 0.18]
    uniform = [1 / 3] * 3
    weak, strong = [0.25, 0.40], [0.45, 0.70]
    specs = [
        ("context A, plug-in", [5, 5], [17, 13], high, weak, (0, 0), 0.25),
        ("context B, Beta", [8, 12], [23, 37], low, strong, (2, 2), 0.25),
        ("three sources, Beta", [5, 8, 7], [21, 17, 22], high, [0.20, 0.45, 0.70], (2, 2), 0.25),
    ]
    for scale in (1, 10, 30):
        m = [40 * scale, 60 * scale]
        l = [550 * scale**2, 450 * scale**2]
        specs.append(("sparse high signal, Beta", m, l, high, weak, (2, 2), 0))
        specs.append(("fixed rho, low signal, plug-in", m, [110 * scale, 90 * scale],
                      low, strong, (0, 0), 1 / 3))
    specs.append(("sparse uniform, Beta", [1200, 1800], [495000, 405000], uniform, weak, (2, 2), 0))
    checks = [calibration_case(rng, *spec) for spec in specs]
    rows = [row for row, _ in checks]
    omega = [0.4, 0.6]
    combined_losses = sum(w * losses for w, (_, losses) in zip(omega, checks[:2]))
    baseline = sum(w * row["baseline_mse"] for w, row in zip(omega, rows[:2]))
    exact = sum(w * row["m_times_mse"]["exact"] / sum(row["verified_by_source"])
                for w, row in zip(omega, rows[:2]))
    aggregate = {"case": "contexts A and B", "context_weights": omega,
                 "baseline_mse": baseline, "plugin_rate_exact": baseline / exact,
                 "mse": measurement(combined_losses, exact=exact)}
    assert rows[0]["plugin_rate_exact"] < 1 < rows[0]["oracle_rate"]
    assert rows[1]["plugin_rate_exact"] > 1
    assert all(row["plugin_rate_limit"] < 1 for row in rows if row["case"].startswith("sparse high"))
    return rows, [aggregate]


def metrics(rows):
    return (v for row in rows for v in row.values() if isinstance(v, dict) and "mc" in v)


def render_summary(data):
    lines = [
        "# Kiểm tra Monte Carlo cho lý thuyết NRF v2", "",
        f"Mỗi cấu hình dùng {REPS:,} lần lặp độc lập, seed {SEED}. "
        "Sai số chuẩn (SE) được tính trên mất mát mỗi lần lặp hoặc trên các cặp độc lập "
        "khi ước lượng phương sai hiệu chuẩn. "
        "Cận Hoeffding và giới hạn tiệm cận có cột đối chiếu riêng trong dữ liệu JSON.", "",
        "| Nhóm | Cấu hình | Đối chiếu chính xác | Sai lệch tuyệt đối lớn nhất | Sai lệch lớn nhất (SE) |",
        "|---|---:|---:|---:|---:|",
    ]
    groups = data["groups"]
    for name, rows in groups.items():
        exact = [v for v in metrics(rows) if "exact" in v]
        lines.append(f"| {name} | {len(rows)} | {len(exact)} | "
                     f"{max(v['abs_error'] for v in exact):.6g} | {max(v['abs_z'] for v in exact):.3f} |")
    lines.extend(["", "Sai lệch tuyệt đối sử dụng đơn vị của đại lượng tương ứng. "
                  "Nhóm nhiều nguồn gồm các đại lượng đã nhân với $m$ hoặc $n$.", "",
                  "## MSE theo số lớp", "",
                  "| K | Nhiễu | Tỷ giá bình phương tối thiểu | Tỷ giá tối ưu trong lớp ước lượng tuyến tính vô hướng |",
                  "|---:|---:|---:|---:|"])
    for row in groups["MSE K lớp"]:
        lines.append(f"| {len(row['p'])} | {row['eta']:.5f} | {row['ls_rate']:.4f} | {row['optimal_rate']:.4f} |")
    binary = groups["Accuracy nhị phân"]
    lines.extend(["", "## Accuracy", "",
                  f"- Phản ví dụ hữu hạn, $n=3$. Tỷ giá đúng tăng từ {binary[0]['accuracy_rate_exact']:.3f}"
                  f" ở $m=1$ lên {binary[1]['accuracy_rate_exact']:.3f} ở $m=3$.",
                  "- Điều kiện gần sạch, $n=9$. Tỷ giá đúng giảm nghiêm ngặt ở cả chín mức ngân sách.",
                  "- Đối chiếu giới hạn cục bộ dùng xác suất sai đúng từ tổng nhị thức.", "",
                  "| n | Sai lệch xác suất sai so với giới hạn, lớn nhất | Sai lệch tỷ giá so với giới hạn, lớn nhất |",
                  "|---:|---:|---:|"])
    local = [row for row in binary if row["delta"] is not None]
    for n in sorted({r["n"] for r in local}):
        rows = [r for r in local if r["n"] == n]
        lines.append(f"| {n} | {max(abs(r['mode_error']['exact_minus_limit']) for r in rows):.6f} | "
                     f"{max(abs(r['accuracy_rate_exact_minus_local_target']) for r in rows):.6f} |")
    bounded = [v for v in metrics(binary + groups["Accuracy K lớp"]) if "upper_bound" in v]
    for exact in (True, False):
        slack = [v["bound_slack"] for v in bounded if ("exact" in v) == exact]
        label = "công thức đúng" if exact else "Monte Carlo"
        lines.extend(["", f"Cận Hoeffding trừ {label} (xác suất chọn sai hoặc regret), "
                      f"min–max trên {len(slack)} đối chiếu là {min(slack):.6f}–{max(slack):.6f}."])
    lines.extend(["", "## Hiệu chuẩn nhiều nguồn và ngữ cảnh", "",
                  "| Cấu hình | m | ρ | Tỷ giá biết độ tin cậy | Tỷ giá plug-in đúng | "
                  "Tỷ giá giới hạn | mM đúng / giới hạn |", "|---|---:|---:|---:|---:|---:|---:|"])
    for row in groups["Hiệu chuẩn nhiều nguồn"]:
        rate = row["plugin_rate_limit"]
        rate_text = f"{rate:.4f}" if rate is not None else "∞"
        mse = row["m_times_mse"]
        lines.append(f"| {row['case']} | {sum(row['verified_by_source'])} | {row['rho']:.5f} | "
                     f"{row['oracle_rate']:.4f} | {row['plugin_rate_exact']:.4f} | {rate_text} | "
                     f"{mse['exact']:.6f} / {mse['limit']:.6f} |")
    uniform = groups["Hiệu chuẩn nhiều nguồn"][-1]["n_times_mse"]
    combined = groups["Gộp ngữ cảnh"][0]
    lines.extend(["", f"Ở cấu hình phân phối đều, $nM$ đúng là {uniform['exact']:.6f}, "
                  f"Monte Carlo {uniform['mc']:.6f}, giới hạn {uniform['limit']:.6f}.",
                  f"Tỷ giá gộp hai ngữ cảnh là {combined['plugin_rate_exact']:.4f}.",
                  "", "Dữ liệu đầy đủ, SE, độ lỏng của cận và tài nguyên có trong [check.json](check.json).", ""])
    return "\n".join(lines)


def main():
    rng = np.random.default_rng(SEED)
    source_rows, contexts = calibration_cases(rng)
    groups = {
        "MSE K lớp": mse_cases(rng),
        "Accuracy nhị phân": binary_cases(rng),
        "Accuracy K lớp": multiclass_cases(rng),
        "Hiệu chuẩn nhiều nguồn": source_rows,
        "Gộp ngữ cảnh": contexts,
    }
    scope = next(line[3:] for line in Path("/proc/self/cgroup").read_text().splitlines()
                 if line.startswith("0::"))
    memory_file = Path("/sys/fs/cgroup") / scope.lstrip("/") / "memory.max"
    metadata = {"seed": SEED, "repetitions": REPS, "numpy_version": np.__version__,
                "max_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                "cpu_affinity": sorted(os.sched_getaffinity(0)),
                "omp_num_threads": os.environ.get("OMP_NUM_THREADS"),
                "scope_memory_max_bytes": memory_file.read_text().strip() if memory_file.is_file() else None}
    data = {"metadata": metadata, "groups": groups}
    out = Path(__file__).resolve().parents[1] / "results" / "theory_v2"
    out.mkdir(parents=True, exist_ok=True)
    (out / "check.json").write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    (out / "summary.md").write_text(render_summary(data))
    print(f"Wrote {out} (peak RSS {metadata['max_rss_kib']} KiB).")


if __name__ == "__main__":
    main()
