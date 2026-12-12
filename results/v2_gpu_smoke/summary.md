# CPU smoke for GPU launch paths

A one-layer random Qwen3 exercised the shared SFT learner with five seed steps and five adaptation steps per method. The same checkpoint produced complete two-item annotation fixtures for BFCL and MetaTool. DPO used a fresh one-layer random Qwen3 with one seed step and two DPO steps for each of six weighting arms. Every verified disagreement had weight 1, and every nonempty arm changed adapter parameters. The initial smoke peak was 992,460 KiB. The rerun with the finalized DPO label protocol used 979,840 KiB. See dpo_regression.log.

The smoke checks cover the CPU forward/backward and output paths. Accuracy from the random models is excluded from the GPU grids. CUDA, 4-bit checkpoint loading and VRAM usage await RTX 3050 execution. `plan.log` validates the GPU grid and reuse manifest without running training.
