"""Temperature and mixture fits using only clean out-of-fold predictions."""
from __future__ import annotations

import numpy as np

from vms3_cpu import TEMPS, stack_weights, temper


def true_probabilities(predictions, labels, temperature, temper_item=None):
    """Extract the probability of the clean label after calibration."""
    if temper_item is None:
        return temper(predictions, temperature)[np.arange(len(labels)), labels]
    return np.array([temper_item(p, temperature)[y] for p, y in zip(predictions, labels)])


def temperature_grid(oof, labels, candidates, grid=TEMPS, temper_item=None):
    """Cache only clean-label probabilities, with columns in candidate order."""
    return {
        float(t): np.column_stack([true_probabilities(oof[c], labels, t, temper_item)
                                   for c in candidates])
        for t in grid
    }


def mixture_nll(probabilities, weights):
    # Sum in candidate order, as in the frozen global-T ablation.
    mixture = sum(w * p for w, p in zip(weights, probabilities.T))
    return float(-np.log(np.clip(mixture, 1e-9, 1)).mean())


def _columns(grid, temperatures):
    return np.column_stack([grid[t][:, j] for j, t in enumerate(temperatures)])


def independent_calibration(grid, temperatures):
    """Choose each temperature by its own NLL, then fit weights with EG 2000."""
    losses = [-np.log(np.clip(grid[t], 1e-9, 1)).mean(axis=0) for t in temperatures]
    fitted = np.asarray(temperatures)[np.argmin(losses, axis=0)]
    return fitted, stack_weights(_columns(grid, fitted))


def global_temperature(grid, temperatures, iters):
    """Fit weights at each shared temperature and retain the first NLL minimum."""
    def fit_at(t):
        weights = stack_weights(grid[t], iters=iters)
        return mixture_nll(grid[t], weights), float(t), weights

    _, temperature, weights = min(map(fit_at, temperatures), key=lambda fit: fit[0])
    return temperature, weights


def pc_mixnll(grid, trial_temperatures, initial_temperatures, initial_weights):
    """Two sweeps over up to six candidates ranked by initial weight (> 1e-3).

    Each trial fits weights with EG 500. The current temperatures can stay off the
    trial grid. Refit the selected temperatures with EG 2000 and keep the initial
    Stack-Cal fit if the refit increases the original mixture NLL.
    """
    temperatures = np.array(initial_temperatures, copy=True)
    probabilities = _columns(grid, temperatures)
    initial_nll = best_nll = mixture_nll(probabilities, initial_weights)
    ranked = np.argsort(-np.asarray(initial_weights), kind="stable")[:6]
    active = [j for j in ranked if initial_weights[j] > 1e-3]
    for _ in range(2):
        for j in active:
            best_temperature = temperatures[j]
            for t in trial_temperatures:
                probabilities[:, j] = grid[t][:, j]
                nll = mixture_nll(probabilities, stack_weights(probabilities, iters=500))
                if nll < best_nll:
                    best_nll, best_temperature = nll, t
            temperatures[j] = best_temperature
            probabilities[:, j] = grid[best_temperature][:, j]

    weights = stack_weights(probabilities, iters=2000)
    if mixture_nll(probabilities, weights) <= initial_nll:
        return temperatures, weights
    return np.array(initial_temperatures, copy=True), np.array(initial_weights, copy=True)


def candidate_values(candidates, values):
    return {f"{name}@{lam}": float(value) for (name, lam), value in zip(candidates, values)}
