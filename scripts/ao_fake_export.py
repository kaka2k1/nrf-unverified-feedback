"""Fake Agent Office route-feedback export (same JSONL schema as route_feedback_export.py) built from the synthetic
generator, ONLY to smoke-test vms_ao_cpu.py before real data exists. Never use for paper numbers.

python scripts/ao_fake_export.py --out data/ao_route/fake_export.jsonl
"""
import argparse
import hashlib
import json
import os

import numpy as np

from nrf import make_benchmark


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--expert-frac", type=float, default=0.35)
    ap.add_argument("--router-acc", type=float, default=0.8)
    a = ap.parse_args()
    b = make_benchmark(seed=4242, noise=0.3, noise_type="context", verify_rate=0.0, n_labels=4)
    rng = np.random.default_rng(1)
    agents = ["coder", "iot", "researcher", "uav"]
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        for part in ("adapt", "test", "seed"):
            d = b[part]
            for i in range(len(d)):
                yt = int(d.y_true.iloc[i])
                routed = yt if rng.random() < a.router_acc else int(rng.integers(4))
                fb = int(d.y_fb.iloc[i]) if part == "adapt" else yt
                src = int(d.source.iloc[i]) if part == "adapt" else 99
                expert = rng.random() < (a.expert_frac if part == "adapt" else 1.0)
                f.write(json.dumps(dict(task_id_hash=hashlib.sha256(f"{part}{i}".encode()).hexdigest()[:12],
                                        text=d.text.iloc[i], domain=str(d.domain.iloc[i]),
                                        routed_agent=agents[routed], router_via="fake", fb_agent=agents[fb],
                                        fb_signal="approve" if fb == routed else "correction",
                                        source_hash=f"u{src}", verified_agent=agents[yt] if expert else None,
                                        ts=0.0), ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
