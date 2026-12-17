# Travel Limits · SEM autofocus and stigmation

**Rohitdutt Pujari** · FAU Erlangen · ML for Microscopy Hackathon 3 · [Challenge 3.25](https://github.com/KalininGroup/2026_ML_for_Microscopy/blob/main/3.%20Active%20Experiment/3.25_Fast%20and%20Robust%20Autofocus%E2%80%93Autostigmation%20Adjustment%20on%20SEM/3.25_README.md) · Research frozen 17 December 2026

[Read the two-page report](docs/Travel-Limits-3.25.pdf) · [Download Focus Lab](https://github.com/rdpujari/travel-limits/raw/main/app/Focus-Lab.html) · [Verify the results](#reproduce-the-results) · [Controller code](focus/code/focus_first.py) · [Evidence and limitations](studies/README.md)

An SEM controller can find the expert setting and then move away. With a 20-image budget, my controller and the supplied PPO agent each visited that setting in about 75% of runs. **They stopped there in 74.72% and 48.49% of runs, respectively.** PPO finished away from the target after reaching it in 18.60% of all runs. In another 8.13%, the agent ended at the target without issuing a stop command.

![Visit and exact stop rates at 20 and 25 images. The orange segment shows how often a controller visited the expert setting but failed to finish there.](app/stops.svg)

I tested every one of the 25,346 starting settings in 40 recorded SEM-FASTGym volumes. Each move changes focus or one stigmator by one or two grid steps. The controller gets a new image after each move. Only the evaluator sees the expert coordinates. These are offline replays of recorded grids with a simulated margin.

Reserving the last four requests for a return to the sharpest setting seen so far raised PPO’s exact stop rate to **62.95%**. The rule still helped when I credited unmodified PPO for finishing at the target without a stop command (56.62%). The return changes the last moves as well as the stopping decision. [Evaluation by volume](studies/Robustness%20325/stop_volumes.csv) · [Return controls](studies/Robustness%20325/equal_summary.csv)

## Try it in Focus Lab

Download [the standalone HTML file](app/Focus-Lab.html) using **Download raw file**, then open it in a browser. The file is about 89 MB because it includes 541 images. It runs offline without Python or a microscope connection.

![Focus Lab shows the starting image, the recorded image after the return, control offsets and sharpness history for volume 32.](app/preview/wide.png)

1. Select **PPO vs return** and press **Play**. Both paths visit the expert setting at image 13. At image 16 the return rule chooses to go back. It finishes at 17. PPO moves on and misses at 20.
2. Select **Manual tuning**. Adjust focus and both stigmators, then choose **Stop and score**. Inspect the saved Agreement path from your starting point. All 343 settings of volume 10 are built in.
3. In **Benchmarks**, change the budget or hold out an acquisition date. Try volume 24 to see a regression. **Stress tests** shows where surface depth misled the search in the EDMORE simulator.

The four paired replays deliberately illustrate recoveries. The [full comparison](studies/Robustness%20325/equal_summary.csv) includes losses. [Viewer details and build instructions](app/README.md)

## Two decisions to test

**When should the controller trust a learned move?** My primary controller, **Agreement**, finds a local focus peak and compares directional texture on either side. It accepts a learned stigmator jump when the predicted direction agrees with the image evidence. Otherwise it searches locally. It pays for intermediate moves, repeats and returns. [Method](focus/analysis/Methods.md) · [Ablations](studies/Robustness%20325/ablation_summary.csv)

**Can an existing policy finish better?** I kept PPO’s recorded actions until four requests remained, honoring earlier stops and exits. If the best multiscale sharpness score so far was within reach, the controller returned there one axis at a time. This uses an extra image score and changes the path. It requires no PPO retraining. [Return function](studies/Robustness%20325/finish_policy.py) · [Matched-cost control](studies/Robustness%20325/equal_cost.py)

### At 25 image requests

| Controller on the authors’ five volume folds | Exact stop | Strict stop | Mean requests |
|---|---:|---:|---:|
| Agreement | **85.00%** | **74.86%** | 20.93 |
| Earlier hybrid | 83.02% | 64.23% | 21.90 |
| Classical search | 77.53% | 55.55% | 21.63 |
| PPO with four requests reserved | 75.81% | 53.88% | 18.55 |
| Supplied PPO | 66.12% | 47.87% | 19.52 |

An **exact stop** matches the expert on all three axes. PPO must issue STOP. A **strict stop** also requires every frame to come from the recorded grid. Both rates use all starts as the denominator within each volume. I averaged seeds within volumes and weighted the 40 volumes equally. The first image counts. Requests measure acquisition cost, not elapsed time.

Agreement used 1.41 more requests on average than PPO. The four-request return improved PPO on 39 of 40 volumes, with fewer requests on average. Reserving two did better still, at 77.93% exact. Four was the main comparison. Two and six were sensitivity tests. Some individual successes became misses. [Controller results](studies/Robustness%20325/stop.csv) · [Return results](studies/Robustness%20325/equal_summary.csv) · [Paired visits](studies/Robustness%20325/joint.csv)

## How well did it transfer?

Holding out each acquisition date during training gave **84.24% exact**, **72.45% strict** and **21.26 requests** for Agreement at 25 images. The earlier hybrid scored 80.50% exact. Six of seven dates favored Agreement. On volume 24 the rate fell from 79.20% to 52.86%. Removing the sign check alone reduced the overall score by just 0.45 percentage points. The larger gain came from changing several decisions together.

Holding out both date and magnification gave 81.06% exact across 33 eligible volumes with one training seed. The supplied PPO checkpoints use different folds, so I excluded them from these comparisons. The same recordings informed multiple design decisions. I cannot establish generalization to unseen specimens without a specimen map and new measurements.

The first optical-only hypothesis missed its criterion. Agreement began as a planned secondary variant. A later rescue recovered 420 paths on a single date and missed its adoption rule. The frozen controller excludes that change. [Decision record](studies/README.md) · [Matched jump test](focus/analysis/agreement/Protocol.md) · [Failure analysis](focus/results/focus/failures.csv)

## Reproduce the results

Run these commands from the repository root with Python 3.12. The first checks use the standard library and work offline.

```sh
python -I -B verify_release.py
python -I -B focus/check.py --paths
python -I -B focus/compare.py
python -I -B app/build.py
```

To run the controller on saved image features, install the pinned packages in a virtual environment. The first replay below checks one start. The next checks all starts for one training seed. Repeat with seeds 326 and 327 for the three-seed comparison.

```sh
python -m pip install -r focus/requirements.txt
python -I -B focus/reproduce.py --volume vol_14 --start 2 0 0
python -I -B focus/reproduce.py --volume all --rule agreement --seed 325
python -I -B replay_returns.py --volume all
```

The return replay uses saved PPO actions and measured scores. The private checkpoints and manuscript are excluded. [Reproduction guide](docs/Reproduce.md) · [Training and raw image checks](focus/analysis/Methods.md)

## Project record

| Folder | What it contains |
|---|---|
| [app](app/) | Current offline viewer, source, visual tests and preview images |
| [focus](focus/) | Portable controller, fitted models, image features, training code and saved trajectories |
| [studies](studies/) | Stopping rules, robustness, failure cases, date refits, optical measurements and simulation results |
| [Full-grid study](Full-grid-study.md) | Earlier controller and PPO checkpoint evaluation |
| [Earlier studies](Earlier-studies.md) | Boundary leakage, starting geometry and diagnostic controls |

The [scientific report](docs/Travel-Limits-3.25.pdf) covers the frozen controller and its comparison with PPO. The Streamlit app, PDFs and videos in earlier experiment folders document earlier versions.

## Sources and acknowledgments

Kevin Zhang shared the PPO checkpoints and suggested testing small sequential moves, acquisition cost, interpretability and transfer across sessions. [SEM-FASTGym V1.0](https://doi.org/10.5281/zenodo.25042491) by Zhang et al. supplies the recorded images under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Software revision and licensing](focus/analysis/Provenance.md) · [Valency literature decisions](focus/analysis/Literature.md) · [Citation](CITATION.cff) · [MIT license for original code](LICENSE)

I started private preparation and exploratory tests on released material before the formal kickoff. [Timeline and disclosures](focus/analysis/Provenance.md). Codex assisted with design, code, experiments, verification and writing. Claude Fable 5.2 reviewed selected evidence and proposed alternatives. ElevenLabs supplied earlier narration. No language model made microscope movement decisions. I have not tested this controller on live hardware.
