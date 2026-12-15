# Travel Limits · SEM autofocus and astigmatism control

**Can two learned corrections help an SEM find focus and correct astigmatism?** In SEM-FASTGym, a controller that combined paired probes with local search stopped at the exact expert setting on **880 of 1,280 starts**. Local search alone succeeded on 425. Both had a 50-image budget. The hybrid used 26.89 images on average and search used 29.30.

[Replay a run](control-study/Replay.html) · [Video, controller at 1:04](pitch/Project%20video.mp4) · [Report](pitch/Scientific%20summary.pdf) · [Executed notebook](control-study/Control%20study.ipynb) · [Protocol](control-study/Protocol.md) · [Results](control-study/controller-results/overall.csv) · [Challenge 3.25 simulator](https://github.com/zzy-kevin/SEM-FASTGym)

![On 1,280 paired simulator starts, both methods succeeded on 379, only the hybrid on 501, only local search on 46, and neither on 354.](docs/paired-stops.svg)

## Follow a run

Download [Replay.html](control-study/Replay.html) with GitHub’s **Download raw file** button and open it locally. Move the acquisition slider to see how each controller spends its budget. Choose **See August 27** to inspect a failure. The replay uses recorded simulator trajectories and works offline.

Run this from the repository root with Python 3.12. It uses the standard library to compare saved outcomes on identical starts.

```sh
python -I -B control-study/paired.py
```

In the `fold open` row, expect 501 hybrid-only successes, 46 search-only successes, 379 shared successes and 354 shared failures. [Per-start records](control-study/controller-results/episodes.csv) · [Rebuild the experiment](control-study/README.md)

## How the controller decides

1. Acquire images one focus step below and above the current setting.
2. Compare directional gradients at four scales. A 64-tree regressor estimates a correction in focus and both stigmator axes. Apply at most two corrections.
3. Probe both sides of each axis and move toward higher sharpness. Stop when a sweep finds no improvement or the remaining budget is too small.

The simulator charges for the first image, probes, corrections and return moves. It scores the final stop. Success requires an exact match on all three axes. [Controller code](control-study/benchmark.py) · [Training and splits](control-study/learn.py)

## What survives a change of split?

Each method starts at the same 32 positions in each of 40 recorded volumes. The simulator’s default margin adds two synthetic steps beyond the recorded grid. Going farther ends the episode.

| Method | Exact stops, volume folds | Exact stops, date holdouts | Mean images, volume folds |
|---|---:|---:|---:|
| Local search | 425 | 425 | 29.30 |
| Adapted Ong | 44 | 44 | 8.14 |
| Adapted MAPFoSt | 118 | 136 | 14.72 |
| Learned corrections alone | 68 | 65 | 15.75 |
| Learned corrections followed by search | 880 | 819 | 26.89 |

With five volume folds, the hybrid also made 390 wrong stops and left the allowed area 10 times. With seven acquisition dates held out in turn, it made 448 wrong stops and left the area 13 times. All five methods missed every one of the 64 starts on August 27. [Inspect volumes 16 and 17](control-study/controller-results/fields.csv)

The dataset does not identify which volumes share a specimen. Neither split establishes performance on unseen materials. These are simulator results. The classical implementations are adaptations. A matched comparison with the complete upstream tuned baselines and five-fold RL agent remains open.

## What happens at a hard travel limit?

In a separate exploratory study, we tried every one of the 25,346 recorded starts. With hard limits and a four-scale sharpness score, the hybrid averaged 80.82% exact stops across volumes and search alone averaged 68.84%. The average gives each volume equal weight.

There is a shortcut under this rule. Each grid is centred on the expert setting. With unrestricted simulator moves and reported motion, an image-blind controller can locate opposite corners and return to their midpoint. This makes the clamped grid useful for diagnosing behaviour at a boundary. The primary table uses the default margin.

[Nine policies](all-starts/README.md) · [Scores by volume](all-starts/sem/recheck.csv) · [Simulator motion rules](https://github.com/zzy-kevin/SEM-FASTGym/blob/95d5048c8623050ba747a8a16940952c23c87350/sem_fastgym/simulator.py#L364-L428)

## Earlier pilot and presentation

The [video](pitch/Project%20video.mp4), [transcript](pitch/Transcript.md), [subtitles](pitch/Narration.srt) and [report](pitch/Scientific%20summary.pdf) cover the pilot and the 1,280-start comparison. The blocked-move pilot used a pretrained actor that had seen all eight fields. Its [replay](benchmark/Compare.html) and `python -I -B check.py` cover that pilot. The 40-volume study trained a separate model on each permitted split.

## Data and contributions

The [SEM-FASTGym V1.0 data](https://doi.org/10.5281/zenodo.25042491) and adapted images are from Zhang et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Pinned simulator](https://github.com/zzy-kevin/SEM-FASTGym/tree/95d5048c8623050ba747a8a16940952c23c87350) · [MIT notice](benchmark/screen/evidence/upstream/LICENSE). No additional licence has been granted for the original project code.

The eight-field pilot preceded the scheduled coding launch on 15 December 2026. The paired analysis, notebook and controller study followed the launch. Codex wrote substantial code, ran experiments and prepared materials. Claude Fable 5.2 reviewed selected evidence and documentation. ElevenLabs George narrated the video with Eleven v4. No language model operated a microscope.
