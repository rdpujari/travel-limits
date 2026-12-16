# Travel Limits · When SEM autofocus rankings change

Rohitdutt Pujari · FAU Erlangen · Microscopy Hackathon 3 · Challenge 3.25 · Solo entry

**Moving one recorded boundary reversed the ranking of two autofocus controllers.** With the same starting images, the learned hybrid went from 76.37% to 47.94% exact stops. A tuned classical search went from 73.80% to 67.75%. An SEM benchmark can reward how a controller handles the sampled area as much as how it reads an image.

In a separate balanced-window test, one ranked joint probe after classical search raised exact stops from **89.08% to 93.86%**. It used 2.19 more acquisitions on average. The gain of 4.78 percentage points missed the five-point requirement. All seven acquisition dates improved, but the same 40 volumes informed the experimental design. The conditional interaction arm stayed closed.

[Reproduce](docs/Reproduce.md) · [Single-probe experiment](diagonal/README.md) · [Geometry auditor](auditor/README.md) · [Limit guard](limit_guard/README.md) · [Valency evidence](docs/Valency.md) · [Development record](#development-record)

![A recorded boundary reverses the hybrid and classical ranking. Equal tuning yields a small difference. Stopping a blocked RL action eliminates exits but loses correct stops.](docs/hero.svg)

[Download the 300 dpi figure](docs/hero.png) · [Figure source](docs/hero.py)

## Three-minute local check

Use Python 3.12. Install the viewer requirements once. The time estimate starts after installation. On Windows, run from the extracted repository root.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -I -B check.py
.\.venv\Scripts\python.exe -I -B verify.py --full
.\.venv\Scripts\python.exe -I -B lab_data/test_app.py
.\.venv\Scripts\python.exe -m streamlit run app.py
```

With the environment active, launch with `streamlit run app.py`. The app uses localhost. Default replay works offline. Only volume 01 has bundled images, with all 343 recorded frames. Other volumes show coordinates unless SEM_DATA points to a verified V1.0 folder. The app uses cached scores, predictions and trajectories. A new volume requires the [feature pipeline and fitting procedure](docs/Reproduce.md).

Open **Boundary replay** at the default start (−1, 0, 2). At request seven the hybrid asks for X = +2 when the adjusted grid ends at +1. Turn on the guard. On this selected example the guarded hybrid takes 23 requests and 41 grid steps. Tuned bounded search takes 18 requests and 47 grid steps. The global rates underneath stay fixed when the example changes.

## What the boundary means

The dataset records a finite range of focus and stigmator settings. The edges reflect data collection choices. They are not calibrated mechanical limits. The reference setting sits in the middle of every original volume. Earlier tests showed that a controller using boundary feedback alone can exploit this geometry. The [auditor](auditor/README.md) computes the best *static* blind guess, assuming every legal setting can be reached in one charged request. It cannot exclude sequential leakage.

In each balanced 4 × 4 × 4 window the reference occupies all 64 possible positions equally often for each local start. Visible limits alone allow a blind exact stop in 1.56% of cases. Visiting 25 distinct settings can cover 39.06%. A visit does not identify which image to keep.

## Results by protocol

Each exact stop has to match the expert focus and both stigmator coordinates. The initial image and every return cost one acquisition. The three protocols have different designs. Do not rank their percentages against one another.

| Recorded windows, cap 25 | Exact stops | Mean requests | Mean grid travel |
|---|---:|---:|---:|
| Tuned classical search | 89.08% | 13.55 | 27.76 |
| Learned two-probe hybrid | 89.51% | 13.82 | 28.91 |
| Zero-correction probes | 88.54% | 16.14 | 30.88 |
| Four-scale classical subset | 89.08% | 13.55 | 27.76 |
| Classical plus one ranked diagonal | 93.86% | 15.74 | 32.40 |
| Classical plus a random diagonal | 91.02% | 15.67 | 32.62 |
| Classical plus a random unseen point | 90.06% | 15.62 | 36.11 |

**Equal tuning.** All arms use 163,840 placements with equal weight per volume within date and then equal weight per date. Nested tuning chose the four-scale score and steps 2 then 1 for classical on every fold, so the restricted subset ties it. Zero correction still pays for probes and landings. The hybrid improved by 0.43 points, with a descriptive 95% interval of −2.21 to +3.08. Four dates improved. The hybrid failed all three advancement tests. [Protocol](PREREGISTRATION_325_EQUALTUNING.md) · [Numbers](equal_tuning/results/decision.json)

**Joint probe.** After a fixed classical stop, the controller uses the observed one-axis losses to rank unseen two- and three-axis neighbors. It measures one candidate and either returns or resumes the unit search. The measured improvement was +4.78 points over classical (descriptive interval +0.95 to +8.62) and +2.84 over a random diagonal (−0.37 to +6.04). The evaluator averages all possible random choices. No branch receives another branch's images. A 15-request sensitivity gained 2.26 points over classical. [Locked protocol](diagonal/Protocol.md) · [Replication and failed gate](diagonal/README.md)

**One shortened boundary.** On 40,110 paired placements, giving the controller the bounds, skipping illegal probes and clipping landings recovered 11,125 of 11,367 previously successful paths lost to the restriction. The modified hybrid reached 79.01% versus 82.47% for tuned bounded search. Travel was 33.53 versus 51.66 grid steps at 18.26 versus 18.19 requests. These indices combine distinct physical axes. They cannot establish time, dose or wear savings. [Study](diagnostics/Window%20325/README.md) · [Guard checks](limit_guard/checked.json)

**RL diagnostic failure.** The supplied deployment actor trained on all 40 volumes. We sampled 16 starts per volume and used the upstream simulator with a cap of 50. At synthetic margin two the actor hit 555/640, versus 372/640 with our clip-and-stop adapter. Exits fell from 11 to zero. A fully blocked move caused STOP, which can preserve containment while destroying accuracy. Under strict recorded limits the same comparison was 370 versus 372. Under clamping it was 412 versus 372. This adapter is a failure example. The actor differs from the learned two-probe model. [Code and all environments](bridge/README.md)

## Interpretation and literature

These are simulations using measured SEM images and, where identified, synthetic exterior frames. No verified mapping connects regions to individual specimens. Dates may share material and the training folds overlap. The seven paired date effects are descriptive. No new-specimen, time-saving, hardware-safety or deployment claim follows. [Earlier studies, pilot and historical media](Earlier-studies.md) remain available for provenance. The files under pitch/ are earlier materials.

[Valency MCP searches](docs/Valency.md) helped separate score quality from search performance. In the archived audit, the four-scale score placed the expert setting first on 40/40 grids versus 34/40 for the original gradient score. Those grids also informed score choice. Paired probes and hybrid search have prior art.

## Development record

Times are CET. The [published agenda](https://kaliningroup.github.io/mic_hackathon_3/agenda/) lists the formal launch on 15 December 2026 at 16:00. Git dates identify commits. Earlier local logs identify pre-launch runs. The hash locks are local evidence, not an external timestamp service.

| Date and time | Commit or receipt | Work |
|---|---|---|
| Dec 15, before 16:00 | [02:04 range lock](benchmark/evidence/sem/lock.json), [10:51 pilot start](benchmark/screen/pilot-run/started.json), [10:53 completion](benchmark/screen/pilot-run/completed.json) | Pre-launch literature and setup, preliminary controller work, nested range experiment and eight-field pilot on the released data. Both earlier experiments entered the repository later. |
| Dec 15, 17:41 | `72e184d` | First commit, including the pre-launch records. |
| Dec 15, 22:11 and 22:50 | `b540ca3`, `48c5477` | Learned model and 40-volume date splits, followed by the clamped all-starts study. |
| Dec 16, 01:29 to 02:04 | `4fe1801`, `6193f96`, `441d0c1` | Default-margin protocol, seven budgets and secondary analysis. The old pitch describes this phase. |
| Dec 16, 10:41 and 11:05 | `744b156`, `eb2e00d` | Probe calibration check and paired boundary study. |
| Dec 16, 12:53 to 13:18 | [Local seal](equal_tuning/preregistration.json), [successful start](equal_tuning/results/START.json), [bridge receipt](bridge/results/done.json), `e0869a1` | Equal tuning, geometry auditor, guard, 50-request diagnostic and Streamlit viewer. Protocol and results first entered Git together. [Initial import failure](equal_tuning/preflight_01/STOP.txt). |
| Dec 16, 15:02 | `b42362f` | Invalid measurements, guard regressions, original bridge code preserved and viewer caveats. |
| Dec 16, 15:06 | `9b6d618`, [locked files](diagonal/results/lock.json), [execution start](diagonal/results/START.json) | Committed the joint-probe rules and code before new evaluation. The same grids and failure modes had already been examined. |
| Dec 16, 15:10 | `07a99a9`, [repeat receipt](diagonal/repeat/done.json) | Original and repeated outcomes, CLI correction and independent path checks. The fifth arm remained closed. |

## Attribution and assistance

[SEM-FASTGym V1.0](https://doi.org/10.5281/zenodo.25042491), Zhang et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [image bundle](lab_data/vol_01.zip) contains unaltered original PNGs renamed by lattice offset. Plots, derived scores and trajectories use the recorded volumes. [Pinned simulator and supplied actor](https://github.com/zzy-kevin/SEM-FASTGym/tree/95d5048c8623050ba747a8a16940952c23c87350) · [Upstream notice](benchmark/screen/evidence/upstream/LICENSE) · [Earlier upstream notice](benchmark/evidence/sem/upstream/LICENSE). The [MIT license](LICENSE) applies to original project software. Third-party material retains its existing terms. [Citation metadata](CITATION.cff).

The eight-field pilot preceded the scheduled coding launch on 15 December 2026. The paired analysis, notebook and controller study followed the launch. Codex wrote substantial code, ran experiments and prepared materials. Claude Fable 5.2 reviewed selected evidence, the new protocol, scoring code and documentation, wrote the script that prints the date-level statistics and drafted parts of this README. ElevenLabs George narrated the video with Eleven v4. No language model operated a microscope.

The AI narration above refers to the historical pitch. For the later experiments, Codex implemented the diagonal comparison, tests, documentation and figure. Claude Fable 5.2 independently proposed a diagonal investigation, challenged assumptions and proposed the conditional interaction model. The recorded numerical comparisons determine the decision.
