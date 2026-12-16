# Travel Limits · SEM autofocus and astigmatism control

Rohitdutt Pujari · FAU Erlangen · solo entry · Microscopy Hackathon 3, challenge 3.25 · December 2026

**Can two learned corrections help an SEM find focus and correct astigmatism?** In SEM-FASTGym, a controller that takes two probe images, applies up to two learned corrections and then searches locally stopped at the exact expert setting on **819 of 1,280 starts**. Every model was trained on other acquisition dates. Local search alone succeeded on 425. Both had a 50-image budget.

In a later exploratory test under hard travel limits, a search that used a four-scale sharpness score and no learning reached 891 of the same starts. This hybrid reached 798 under that rule. The four-scale controllers have not been run under the default margin, so we do not yet know how much of the gain belongs to the learned corrections.

[Replay a run](control-study/Replay.html) · [Video, controller at 1:04](pitch/Project%20video.mp4) · [Report](pitch/Scientific%20summary.pdf) · [Executed notebook](control-study/Control%20study.ipynb) · [Protocol](control-study/Protocol.md) · [Results](control-study/controller-results/overall.csv) · [Challenge 3.25 simulator](https://github.com/zzy-kevin/SEM-FASTGym)

![On 1,280 paired simulator starts, both methods succeeded on 379, only the hybrid on 501, only local search on 46, and neither on 354.](docs/paired-stops.svg)

The figure shows the five volume folds under the default margin: 880 exact stops for the hybrid and 425 for local search.

## Results on the same 1,280 starts

Every method runs from the same 1,280 starts, 32 drawn from each of 40 recorded volumes. The simulator's default margin adds two synthetic steps beyond the recorded grid, and going farther ends the episode. Hard limits clamp motion at the recorded edge.

| Method | Date holdouts, default margin | Volume folds, default margin | Date holdouts, hard limits |
|---|---:|---:|---:|
| Local search | 425 | 425 | 427 |
| Adapted Ong | 44 | 44 | 44 |
| Adapted MAPFoSt | 136 | 118 | 133 |
| Learned corrections alone | 65 | 68 | 61 |
| Learned corrections followed by search | 819 | 880 | 798 |
| Four-scale search, no learning (exploratory) | not run | not run | 891 |
| Four-scale score, learned corrections then search (exploratory) | not run | not run | 1,031 |

The default-margin columns are the primary result. Across the seven acquisition dates, the hybrid's gain over local search averaged 28.9 percentage points (95% t interval 13.2 to 44.6, exact sign-flip p = 0.031). It was positive on six dates and zero on August 27.

With date holdouts the hybrid made 448 wrong stops and left the allowed area 13 times. With five volume folds it made 390 wrong stops and left the area 10 times. Mean images per run were 28.88 for the date-holdout hybrid, 26.89 for the volume-fold hybrid and 29.30 for local search.

Under the default margin, all five methods missed every one of the 64 starts on August 27. Under hard limits the four-scale search reached 33 of them and the four-scale hybrid 24. [Inspect volumes 16 and 17](control-study/controller-results/fields.csv)

The last two rows come from a separate study of all 25,346 recorded starts, restricted here to the same 1,280. We chose the four-scale score after seeing these volumes. [The script that prints these rows and intervals](all-starts/same_starts.py)

## What this does not show

- Performance on a microscope. Every result replays recorded images in a simulator.
- Performance on unseen specimens. The dataset does not identify which volumes share a specimen, so neither split establishes it.
- A ranking of published methods. The Ong and MAPFoSt rows are our adaptations. A matched comparison with the complete upstream tuned baselines and five-fold RL agent remains open.
- Tolerance to small errors. Success requires an exact match on all three axes, so a stop one step away counts as a failure.
- What the learned corrections add to a better sharpness score under the default margin. That run is the next test.

## Check it yourself

Run this from the repository root with Python 3.12. It uses the standard library to compare saved outcomes on identical starts and finishes in about a second.

```sh
python -I -B control-study/paired.py
```

In the `day open` row, expect 455 hybrid-only successes, 61 search-only successes, 364 shared successes and 400 shared failures. The `fold open` row gives 501, 46, 379 and 354. [Per-start records](control-study/controller-results/episodes.csv)

A second script prints the four-scale rows of the table, the August 27 counts and both date-level intervals from the saved outcomes. It also uses the standard library and takes about two seconds.

```sh
python -I -B all-starts/same_starts.py
```

To watch a run, download [Replay.html](control-study/Replay.html) with GitHub’s **Download raw file** button and open it locally. Move the acquisition slider to see how each controller spends its budget. Choose **See August 27** to inspect a failure. The replay uses recorded simulator trajectories and works offline.

Rebuilding the experiment needs the dataset and the packages pinned in [requirements.txt](control-study/requirements.txt). [Rebuild the experiment](control-study/README.md)

## How the controller decides

1. Acquire images one focus step below and above the current setting.
2. Compare directional gradients at four scales. A 64-tree regressor estimates a correction in focus and both stigmator axes. Apply at most two corrections.
3. Probe both sides of each axis and move toward higher sharpness. Stop when a sweep finds no improvement or the remaining budget is too small.

The simulator charges for the first image, probes, corrections and return moves. It scores the final stop. [Controller code](control-study/benchmark.py) · [Training and splits](control-study/learn.py)

## What happens at a hard travel limit?

In a separate exploratory study, we tried every one of the 25,346 recorded starts. With hard limits and a four-scale sharpness score, the hybrid averaged 80.82% exact stops across volumes and search alone averaged 68.84%. With the original score the same two controllers averaged 61.57% and 32.11%. The average gives each volume equal weight.

Averaged by date, the four-scale hybrid's gain over the four-scale search is 9.7 percentage points, with a 95% interval from −5.7 to +25.1. It was positive on six of seven dates and negative on August 27.

There is a shortcut under this rule. Each grid is centred on the expert setting. With unrestricted simulator moves and reported motion, an image-blind controller can locate opposite corners and return to their midpoint. This makes the clamped grid useful for diagnosing behaviour at a boundary.

[Nine policies](all-starts/README.md) · [Scores by volume](all-starts/sem/recheck.csv) · [Simulator motion rules](https://github.com/zzy-kevin/SEM-FASTGym/blob/95d5048c8623050ba747a8a16940952c23c87350/sem_fastgym/simulator.py#L364-L428)

## Repository layout

| Path | Contents |
|---|---|
| `control-study/` | The 40-volume controller study: protocol, code, per-start results, replay and notebook |
| `all-starts/` | The exploratory study of all 25,346 starts under hard limits, with nine policies |
| `benchmark/` | The earlier blocked-move pilot on eight fields, with its evidence and older copies of the video and report |
| `pitch/` | Video, transcript, subtitles and two-page report |
| `docs/` | Figure source and reproduction notes |
| `check.py` | Verifies the pilot's evidence manifest (about ten seconds) |
| `Paired_starts.ipynb` | Notebook that rebuilds the pilot's 512 paired starts from the trajectory logs |

## Earlier pilot and presentation

The [video](pitch/Project%20video.mp4), [transcript](pitch/Transcript.md), [subtitles](pitch/Narration.srt) and [report](pitch/Scientific%20summary.pdf) cover the pilot and the 1,280-start comparison. They predate the all-starts study. The blocked-move pilot used a pretrained actor that had seen all eight fields. Its [replay](benchmark/Compare.html) and `python -I -B check.py` cover that pilot. The 40-volume study trained a separate model on each permitted split.

## Data and contributions

The [SEM-FASTGym V1.0 data](https://doi.org/10.5281/zenodo.25042491) and adapted images are from Zhang et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Pinned simulator](https://github.com/zzy-kevin/SEM-FASTGym/tree/95d5048c8623050ba747a8a16940952c23c87350) · [MIT notice](benchmark/screen/evidence/upstream/LICENSE). No additional licence has been granted for the original project code. To cite this work, use [CITATION.cff](CITATION.cff).

The eight-field pilot preceded the scheduled coding launch on 15 December 2026. The paired analysis, notebook and controller study followed the launch. Codex wrote substantial code, ran experiments and prepared materials. Claude Fable 5.2 reviewed selected evidence and documentation, wrote the script that prints the date-level statistics and drafted parts of this README. ElevenLabs George narrated the video with Eleven v4. No language model operated a microscope.
