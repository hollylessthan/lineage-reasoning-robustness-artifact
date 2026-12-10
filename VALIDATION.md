# Reproduction validation

The initial export was validated locally on Python 3.12.14 with NetworkX 3.6.1, PyTorch 2.14.0+cpu, and torch-geometric 2.8.0.post1. All 43 unit tests passed. The full reproduction command passed comparisons of all frozen scientific outputs and regenerated manuscript sensitivity checks. The machine-readable report for that run is available in the tagged `artifact-v1.0` snapshot. CI separately targets the original Python 3.11.16 environment.

The compared frozen outputs are the complete structures, including per-edit and per-edge evidence, not just headline aggregates. No corpus questions, graph-edit rules, null sampler, or scientific implementation were changed during export. The environment dependency versions were pinned. A new orchestration script performs revision and checksum checks and regenerates the previously separately reported sensitivities. The export contains no development history, internal reviews/planning, raw upstream datasets, model API clients, or credentials.

The artifact PR has been reviewed and merged. The released commit, `2f1bf7b78693197c245da86b7c6ea659f7da5dd8`, passed full GitHub reproduction on Python 3.11.16 (workflow run 37178714884), including all 43 tests. It is published as `artifact-v1.0` and archived at https://doi.org/10.5281/zenodo.23131405 . The DOI metadata identifies the same release version. Later documentation updates on `main` do not alter that released commit or archive.

## Camera-ready reproduction

The camera-ready branch passed the [full GitHub Actions reproduction](https://github.com/hollylessthan/lineage-reasoning-robustness-artifact/actions/runs/48405400624), including DW-Bench and the seven frozen output comparisons. The historical v1.1 tag retains `local-reproduction.json`, recording its full local run. It is not a validation record for v1.2.

The released commit, `c00046129562a76a362b5916defd4fdea5029e42`, is published as [`artifact-v1.1`](https://github.com/hollylessthan/lineage-reasoning-robustness-artifact/releases/tag/artifact-v1.1) and archived at [10.5281/zenodo.25024902](https://doi.org/10.5281/zenodo.25024902). Later documentation updates on `main` do not alter that released commit or archive.

`EXPORT_MANIFEST.json` lists SHA-256 hashes for the tracked export files, excluding the manifest itself. Regenerate it after any change to the files included in a release snapshot.

## Numerical tie correction (v1.2)

The v1.1 Spearman implementation could return values just above or below 1 for identical rank vectors, breaking mathematical ties in the nested ranking-gap analysis. The correction returns exact perfect correlations and bounds residual roundoff. The 21-project association becomes 0.9912727272727273 for both severity and lost-reachability ranking gaps; the ten-project association, reported bootstrap interval, permutation p-value, leave-one-out range, and expected verification coverage remain unchanged. Frozen downstream statistics and their checksums are updated. Historical validation runs above refer to earlier snapshots.

The corrected numerical implementation at `56055c7f45564f4c5ccfc9eb507c783e0c4ae05f` passed [full CI run 48455807801](https://github.com/hollylessthan/lineage-reasoning-robustness-artifact/actions/runs/48455807801): 45 tests and all seven output comparisons, including DW-Bench. The released snapshot also includes an exact two-sided permutation check for the exploratory six-project subset (74/720, p = 0.10277777777777777 for both gaps).

The released commit, `8ecf70178acf83da19f70bffc8075a5bd6bc894c`, passed [full reproduction run 48457751989](https://github.com/hollylessthan/lineage-reasoning-robustness-artifact/actions/runs/48457751989), including 45 unit tests and all seven frozen output comparisons, with DW-Bench enabled. It is published as [artifact-v1.2](https://github.com/hollylessthan/lineage-reasoning-robustness-artifact/releases/tag/artifact-v1.2) and archived at [10.5281/zenodo.25030105](https://doi.org/10.5281/zenodo.25030105). The current `ci-reproduction.json` records this verified release-commit run and uploaded evidence digest; it is a CI-derived record, not a local run. The immutable v1.2 snapshot contains the earlier candidate-run record. These post-release documentation updates on `main` do not alter the released commit or archive.
