# Archive manifest

The original manifest was recorded on 2026-11-20 at 01:43 KST. The table below maps the distributed excerpts to their originals.

The excerpts use neutral labels for historical lab tools and omit some internal commentary and provenance details. Each protocol’s `.sha256` sidecar records the digest of its **original pre-distribution bytes**. The originals are held outside this archive.

## Files moved out of the distributed archive

These were batch-1 brainstorming notes, or an unused draft not `\input` by `supplement.tex`, and are unrelated to the numerical claims in the paper.

| Path | Original SHA-256 |
|---|---|
| `root/DEVIATIONS.md` | `643eeb8c4ddcdf994f4359fa252b6023e09ef2f41ce1d0e6f164d157c9cd1211` |
| `root/FROZEN.md` | `35842b50625abbaedfe43a886a9d9008f72fdcf4a97d17156fc81f7dbfebf3ce` |
| `root/FROZEN_X9.md` | `2c31e0f90ce930033fe5e065ef44602d12ee7f3ee041095a734fe99b14e48a9f` |
| `root/REPORT.md` | `ec7d376e0892f44d3c0acde6e1d802261853156cafc2e648e4648df8116ad66f` |
| `../../appendix/proof_d2_pre_v6.tex` | `04fc89a6f8283f89745235a904bd76aca4b26bed1fcffaa07fa11a833c12cd2f` |

## Distributed protocol and report excerpts

| Path | SHA-256 of original | SHA-256 of distributed copy |
|---|---|---|
| `y5x/FROZEN_Y5X.md` | `7149db64981ee9d936292b730de6494e4464b94a6e84fdcb11c956e1fd5de164` | `c15a570a1ebe3a41c6079cc3a613f56676886c9cce89126bf32c4687f74ac351` |
| `y5x/FROZEN_Y5X_NU.md` | `68e8d5c24012d33947b37622206ba4b2ede851cc8dac30e8ea738d0550687e2c` | `8ac7c1d20129e8fafde69ac9d951660fad1ec6e4fdc32903bf9440048d0799c2` |
| `y5x/FROZEN_Y5X_D2CLEAN.md` | `e661a662a39f4fb256dd32d0defc4c9aa11a745384426d5f259a840297effe2e` | `e14546d3414749474bbfb5a696996f5c020d14d4b7c891ea35f56f670329261c` |
| `y5x/FROZEN_Y5X_D2.md` | `f94b5301707e0d3da583e6d8c4c2e83e92c36668e101ac235fc4af92467beaad` | `9f2c8e74dc4c55fc3c34692bc5a5d880922bdcf5987935f324900c25a7574264` |
| `y5x/FROZEN_D3_STAGE1.md` | `1e6524c6d228eba5377cac604ae2aec893f14ad7a51c7df9e522c5892bcfb40b` | `fabfa3fdc68097a55f2db071899995654498eedb88f2d0f0df6716c9af87b416` |
| `y5x/FROZEN_D3_STAGE2.md` | `64c74fa755c1832aaad03147ed214ca4e6ea6e372de957bcf69cced3b102d260` | `caa73e5b2787b40b93bc7ae165c529408f1a6b280ecb1b2105d22b26bcd59d5b` |
| `y5x/FROZEN_D3_STAGE3.md` | `5f4f8e20cc53e818661b5a0c2afc9dd6f3a8b5e5f964cce334fc137cb584e326` | `d3a26c476184364149df318f564c3c3f6186f70235d2ec83d0a695af2d1d07b3` |
| `y5x/REPORT_Y5X.md` | `a6559b65fbab4a31d089366a7c38e86a8cff22bd74e6e33c11b534bc443fdc46` | `acc1e6e62a38205907f31ad716e7463547308050a8640145a54cb0375b5f2226` |
| `y5x/simulate_lambda_a.out` | `de1a92046534519e63cbb7a77203e36eacf3dae6d7a651509e715f12d849aebf` | `0d90099d8723d6684f540b5e1113b46293ffac9457ec4bc07ce1d64e499b1b11` |
| `d2_hp_rerun/REPORT.md` | `8cd08e96f95abcae93975ae202f0221f48369fb5605ac65229acfe4eaac4e24a` | `04a21939e002f21139b9e57700a3dc46bce6c12c00cac945c9b0e93aa2f27202` |

Two earlier distributed copies had different digests. The earlier `y5x/FROZEN_Y5X_D2CLEAN.md` (`7020488a85b300e31bf7f7a8cdda7139ba1c446c143cc5dad5634370da384f2e`) included an internal percentage assessment in its final paragraph. The earlier `y5x/FROZEN_D3_STAGE3.md` (`ac825fb9ccdcc985cc83a441d20d1c66497c8df507b1f2a82973a1a373c7d929`) included a confirmation-status label in its introduction. These passages account for the differences between the earlier copies and the versions distributed here.

In `y5x/FROZEN_Y5X.md` only the final line differs from the original: an internal percentage label on the recorded decision rule was replaced by neutral wording. The protocol, the criteria and the rule's conditions are unchanged.

The distributed [scale-simulation output](y5x/simulate_lambda_a.out) uses a neutral header. The [rerun procedure](INDEX.md#rerunning-the-scale-reconstruction) compares the reconstruction from the recipe with this copy byte for byte. The original script was lost.

## Other comment and output edits (not frozen protocol hashes)

In `../../code/verify_proof_constants_v2.py`, comments and one dictionary key were renamed by lemma number (`Lemma 4`, `Identity (2)`, `Lemma 6`, `path_constant_1_480`). The rerun reported OVERALL PASS. This package includes the script and its result, `proof_constants_v2.json`, which reproduces every value in the original JSON under the updated key names. The historical stdout file, `run_v2.out`, is absent. The original digests were `a0301c1ad5c81ff8a71496bd42d8bd5f1e9776fd5c634c2c6eb54ddc5f8e6874` for the script, `e729d5832ba41312dd1aeba620d261ed045a1af9effa65faf2c5d5e92efa3259` for the JSON, and `f00fd5b65d813e4102687fa6ac3e2d77511f243952400c99d5e1fc86350c2b24` for the stdout file.


The distributed-copy digest for `d2_hp_rerun/REPORT.md` was updated on 2026-11-20 to `04a21939e002f21139b9e57700a3dc46bce6c12c00cac945c9b0e93aa2f27202`, matching the file in this package after the two post-hoc disclosure edits. The SHA-256 of the original (pre-distribution) bytes is unchanged.
