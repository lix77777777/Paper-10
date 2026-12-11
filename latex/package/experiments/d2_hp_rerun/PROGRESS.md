# Paper 10 2D high-precision rerun — progress

**Status: COMPLETE** (2026-11-19, Asia/Seoul). Do not rerun the 11 seeds unless a file below is missing or a checksum check fails. Do not edit v9 tex/pdf.

## What this is

Follow-up to the official `FROZEN_Y5X_D2CLEAN` Part A exact-risk cell (`d=2`, `ν=3/2`, `κ=3`). The pre-registered residual gate is unchanged: a seed is valid iff `relres < 1e-10`. No samples were dropped. Work was CPU-only on the box; spend $0.

## Artifacts (read these first)

| file | role |
|---|---|
| `REPORT.md` | Writeup of the post hoc follow-up: diagnosis, commands, per-seed numbers, scores, verdict, Theorem 5.1 note |
| `rerun.jsonl` | 11 lines, one per previously UNRESOLVED seed; last record per `(n,seed)` wins |
| `pair_stats.jsonl` | Torus close-pair diagnostics (unresolved seeds + a few already-valid controls) |
| `score.json` / `score.py` | Combined official-valid + rerun scoring against the frozen criteria |
| `hp_solver.py` | Mixed-precision solver (float64 `K`,`M` as in `exact_risk.py`; DD residual; DD coefficient IR) |
| `TIME_START.txt` | `start_epoch=1795091238` (~21:27 KST) |

`cache/` may be empty; large `KM_*.npz` matrices were deleted after each successful solve.

## Completion checklist

- [x] Located official protocol, `d2clean_parta.jsonl`, and the 11 UNRESOLVED seeds
- [x] Diagnosed residual failures (float64 residual floor ~ `eps * cmax` from close pairs)
- [x] Self-checked solver vs G3 seed 400 and bit-identity of tiled vs official assembly
- [x] Reran all 11 unresolved seeds; all 11 now have `relres < 1e-10`
- [x] Scored the full Part A grid (official already-valid seeds kept; unresolved replaced by rerun)
- [x] Wrote `REPORT.md`
- [ ] Did **not** edit `/workspace/preprints_v2/review/p10_v9.pdf` or any v9 tex (left for a later revision)

## If this directory is ever incomplete

1. Read `REPORT.md` and this file.
2. Count `rerun.jsonl` (need 11 unique `(n,seed)` with `status=ok`). Expected keys: `(2000,805), (2000,809), (4000,800/801/803/805/806), (8000,800/801/802/803)`.
3. Re-run only missing seeds: `PYTHONUNBUFFERED=1 python3 hp_solver.py N 1.5 SEED`.
4. Do not start unblocked DD Cholesky at `n>=2000` (it was tried on `n=8000` seed 800 and killed as too slow). Use `ir_f64_factor_ddc` in `hp_solver.py`.
5. Then `python3 score.py` and update `REPORT.md` from the recomputed numbers only.

## Verdict (see REPORT.md for digits)

Against the pre-registered Part A criteria, after the high-precision cleanup: **H-SUPPORTED**. Control `ν=1/2` was already valid in the official run and was not rerun: **PASS**. Theorem 5.1 does not depend on this cell.
