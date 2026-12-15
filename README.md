# Travel Limits

**Can a learned correction get a scanning electron microscope close enough for local search to finish?** In SEM-FASTGym, a hybrid controller stopped at the exact expert setting on 880 of 1,280 starts across 40 held-out volumes. Local search alone succeeded on 425. The learned controller alone managed 68. All three had a 50-image limit and the same two-step synthetic margin.

[ML for Microscopy Hackathon 3](https://kaliningroup.github.io/mic_hackathon_3/) · [Challenge 3.25 simulator](https://github.com/zzy-kevin/SEM-FASTGym) · [Watch the demo](pitch/Project%20video.mp4) · [Transcript](pitch/Transcript.md) · [Subtitles](pitch/Narration.srt) · [Two-page report](pitch/Scientific%20summary.pdf)

## New comparison on every recorded start

Under hard travel limits, the learned controller followed by multiscale sharpness search scored **80.82%** across volumes. Multiscale search alone scored 68.84%. The original hybrid reached 61.57% under these same conditions. The new combination won six of seven date groups. On August 27, search alone was better. All four main methods were rerun with the original simulator on all 25,346 starts.

[Compare nine policies by date](all-starts/Results.html) · [Full study and checks](all-starts/README.md) · [Evidence and prior art](all-starts/Sources.md)

The report and video above cover the earlier 1,280-start study with a synthetic margin. Keep the two motion rules and start sets separate.

## Follow a controller from start to stop

Download the repository and open [the offline replay](control-study/Replay.html). Pick a starting offset and move the acquisition slider. The two traces show the distance remaining after each image. Choose **See August 27** to inspect a failure that the overall score hides. All five methods missed every one of the 64 starts on that acquisition date.

The hybrid still made 390 wrong stops and 10 exits in the volume comparison. When we held out entire acquisition dates instead, correct stops fell to 819. We reused the same starts. Neither test establishes performance on independently identified specimens or real hardware.

[Control study](control-study/README.md) · [Executed notebook](control-study/Control%20study.ipynb) · [Scores by volume](control-study/controller-results/fields.csv) · [All trajectories](control-study/controller-results/)

Run `python -I -B control-study/paired.py` from the root to check the paired wins and losses without installing the simulator.

## Replay a blocked move

**In the SEM-FASTGym simulator, a microscope controller requests a move and the position stays put. Should it retry or reverse?** At a hard travel limit, the original policy stopped correctly on 350 of 512 starts. Retrying once recovered 79 more correct stops. Reversing immediately recovered 84. Both interventions also turned some timeouts into wrong stops. The policy had seen all eight fields in training.

![At a hard limit the unmodified policy, retry and reversal produce 350, 429 and 434 correct stops from the same 512 starts.](docs/overview.png)

Clone or download the repository. Open [benchmark/Compare.html](benchmark/Compare.html) locally. Follow **Blocked move**, **Next decision** and **Outcomes**. The recorded example uses a hard limit. Change the motion setting to see what happened to the same starts in the two tables below the replay.

| What you want to do | Start here |
|---|---|
| See a recovery and a wrong stop | [Executed notebook](Paired_starts.ipynb) · [Individual trajectories](benchmark/screen/pilot-run) |
| Verify the recorded outcomes | Run `python -I -B check.py` with Python 3.12 at the repository root. Expect 350, 429 and 434 correct stops under the clamp. |
| Inspect the controller | [Policy wrapper](benchmark/screen/screen.py) · [Pre-run protocol](benchmark/screen/Pilot.md) · [Configuration](benchmark/screen/Pilot.json) |
| Rebuild the simulation | [Data and environment guide](docs/Reproduce.md) · [Full inference commands](benchmark/README.md) |

The quick check runs in a temporary copy with the Python standard library. It needs no GPU, API key or microscope.

## Where did reversal help?

We tested the same pretrained autofocus and astigmatism policy from 64 starting positions in each of eight recorded fields. The policy saw images, motion history and the remaining budget. The evaluator knew the actual offsets. Each run allowed at most 50 images.

| Response to a fully blocked move | Correct at boundary, 264 starts | Correct in interior, 248 starts | Mean images per start |
|---|---:|---:|---:|
| No guard | 143 | 207 | 28.18 |
| Retry once | 222 | 207 | 23.81 |
| Reverse immediately | 226 | 208 | 23.41 |

**83 of the 84 extra correct stops came from boundary starts.** Compared with retry, immediate reversal changed only five outcomes. Three wrong stops and two timeouts became correct stops, all in fields 17, 19 and 24. With the default simulator margin, none of the three variants encountered a fully blocked step. All three had the same outcomes at the default margin (429 correct, 45 wrong, 38 timeouts). Retry at the hard limit also had 429 correct stops, with 36 wrong and 47 timeouts.

The pilot also asked whether the movement limit changed which policy performed better. The unmodified actor beat the one-step gradient search in all eight fields under both conditions. Its mean advantage narrowed from 56.64 to 40.63 percentage points. **The ranking did not reverse.** [Field contrasts](benchmark/screen/pilot-run/contrasts.csv) · [Overall results](benchmark/screen/pilot-run/overall.csv) · [Paired outcomes](benchmark/Paired%20outcomes.csv)

## When can fewer timeouts be worse?

Immediate reversal turned 84 timeouts into correct stops and five into wrong stops. It left 45 timeouts. If a wrong stop costs more than 17.8 timeouts, the unmodified policy has lower total penalty under this simple model. That calculation ignores acquisition cost. We added the [cost example](Paired_starts.ipynb) after the pilot to make the trade-off explicit. A real operator would need to supply those costs.

## Limits and attribution

All results come from simulation. The pilot used a released actor that had seen all eight fields in training. The separate 40-volume study trained its own controllers on each allowed partition. The results cannot establish transfer to new specimens or real hardware. The pilot used an ONNX policy with movement rules. The held-out study used trees and image gradients. No language model operated a microscope.

The exploratory pilot ran before the scheduled coding launch on 15 December 2026. The earlier report and video in the benchmark folder describe that work. The updated materials in the pitch folder also include the later studies. The paired outcome analysis and notebook followed the launch. The [earlier range study](benchmark/evidence/sem/README.md) covers 21,952 episodes with a different 25-image budget. Codex wrote substantial code, ran the experiments and prepared these materials. ElevenLabs George narrated the video with Eleven v4. Claude Fable 5.2 reviewed selected pilot evidence and documentation. It did not rerun the controller.

Data and adapted field images come from [Zhang et al., SEM-FASTGym V1.0](https://doi.org/10.5281/zenodo.25042491), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [upstream code](https://github.com/zzy-kevin/SEM-FASTGym/tree/95d5048c8623050ba747a8a16940952c23c87350) and [MIT notice](benchmark/screen/evidence/upstream/LICENSE) accompany the replay. No additional license has been granted for the original project code.
