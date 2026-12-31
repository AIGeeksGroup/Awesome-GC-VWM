# [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) Awesome Geometry-Consistent Video World Models

<img width="1280" height="1024" alt="image" src="https://github.com/user-attachments/assets/4d6f0e82-43f3-4d90-af2d-9430ffa57724" />

A curated and continuously updated list of papers, datasets, and benchmarks for **Geometry-Consistent Video World Models (GC-VWM)** — generative video models that preserve stable scene geometry across viewpoints, time horizons, and camera trajectories.

> **Geometry-Consistent Video World Models: A Survey**
>
> [Zida Yang](https://scholar.google.com/citations?user=0XE_GW4AAAAJ&hl=en)\*, [Yihao Lu](https://scholar.google.com/citations?user=4DmNPG8AAAAJ&hl=en)\*, [Liyang Wang](https://www.linkedin.com/in/liyang-w-16ef97b1a/)\*, [Zeyu Zhang](https://steve-zeyu-zhang.github.io/)\*<sup>†</sup>, [Ling Shao](https://ling-shao.github.io/), [Hao Tang](https://ha0tang.github.io/)<sup>‡</sup>
>
> \*Equal contribution. <sup>†</sup>Project lead. <sup>‡</sup>Corresponding author.
>
> ### [SSRN preprint](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7420018)

> [!NOTE]
> Explore the [46-record evidence set](evidence/) and [reproduce its counts](evidence/check.py) with Python. The citation below refers to the public SSRN version.


[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/AIGeeksGroup/Awesome-GC-VWM?style=social)](https://github.com/AIGeeksGroup/Awesome-GC-VWM)


---

## Explore the collection

[Methods](#methods) · [Datasets](#datasets) · [Benchmarks](#benchmarks) · [Further reading](#further-reading) · [Citation](#citation)

What happens when a camera turns away from a moving object and then comes back? An earlier image can be an excellent reference for the wall and a poor reference for the object. We separate the state a method reads from the evidence its evaluation provides.

- The [design matrix](evidence/records.csv) covers 46 methods and components, with a version link and one selected test per entry.
- The [systems inventory](evidence/systems.csv) records a time or rate for 34 of 46 entries, identifies the operation timed and separates device recommendations from measured memory. Seven [external measurements](evidence/external_costs.csv) identify the reporting teams and test settings.
- The [April reading list](https://github.com/AIGeeksGroup/Awesome-GC-VWM/blob/928260ca1045871b1538906d7d4acf6b4dd91077/README.md) preserves the earlier taxonomy, illustrations and 44-entry comparison. Use the current tables for identifiers and links.

## Methods

Membership is fixed at April 2026. Links identify the technical versions used. C describes a retained spatial read (Y), no such read in the specified configuration (N), a setup or clip proxy (P) or optional reuse (V). [Coding notes](evidence/README.md) explain the distinction. The test is one observation selected for each method.

| ID | Method | C | Test | What the source measures |
|---|---|:---:|---|---|
| 01 | [MotionCtrl](https://arxiv.org/abs/2312.03641v2) | N | Pose | Complex-path CamMC |
| 02 | [DynamiCrafter](https://arxiv.org/abs/2310.12190v2) | N | Quality | UCF-101 FVD |
| 03 | [GenWarp](https://arxiv.org/abs/2405.17251v2) | N | View | RE10K long-range PSNR |
| 04 | [CameraCtrl](https://arxiv.org/abs/2404.02101v2) | N | Pose | RE10K T2V RotErr |
| 05 | [CamI2V](https://arxiv.org/abs/2410.15957v3) | N | Pose | RE10K I2V CamMC |
| 06 | [CameraCtrl II](https://arxiv.org/abs/2503.10592v1) | N | Pose | Mixed I2V TransErr |
| 07 | [SEVA](https://arxiv.org/abs/2503.14489v2) | N | View | RE10K V-split PSNR |
| 08 | [RealCam-I2V](https://arxiv.org/abs/2502.10059v2) | P | Pose | RE10K metric CamMC |
| 09 | [EPiC](https://arxiv.org/abs/2505.21876v2) | P | Pose | RE10K I2V CamMC |
| 10 | [Geometry Forcing](https://arxiv.org/abs/2507.07982v2) | N | Return | RE10K loop RVE |
| 11 | [Memory Forcing](https://arxiv.org/abs/2510.03198v1) | Y | Memory | Minecraft memory LPIPS |
| 12 | [DaS](https://arxiv.org/abs/2501.03847v2) | P | Pose | RE10K small-motion RotErr |
| 13 | [Context as Memory](https://arxiv.org/abs/2506.03141v2) | N | Return | UE5 return LPIPS |
| 14 | [PanoWan](https://arxiv.org/abs/2505.22016v2) | N | Geometry | Longitude seam error |
| 15 | [CamCloneMaster](https://arxiv.org/abs/2506.03140v2) | N | Pose | RE10K/Koala CamMC |
| 16 | [ViewRope](https://arxiv.org/abs/2602.07854v3) | N | Return | ViewBench 30 deg LCE |
| 17 | [UCPE](https://arxiv.org/abs/2512.07237v2) | N | Pose | RE10K zero-shot RotErr |
| 18 | [UCM](https://arxiv.org/abs/2602.22960v2) | Y | Return | Cycle LPIPS |
| 19 | [LIVE](https://arxiv.org/abs/2602.03747v1) | N | Quality | RE10K 0-200f LPIPS |
| 20 | [Causal Forcing](https://arxiv.org/abs/2602.02214v6) | N | Quality | VBench aggregate |
| 21 | [World-R1](https://arxiv.org/abs/2604.24764v4) | N | Geometry | 3DGS fit PSNR |
| 22 | [RELIC](https://arxiv.org/abs/2512.04040v1) | N | Pose | Action RPE translation |
| 23 | [WorldPack](https://arxiv.org/abs/2512.02473v3) | N | Return | LoopNav ABCA-50 LPIPS |
| 24 | [Infinite-World](https://arxiv.org/abs/2602.02393v2) | N | Memory | Human memory rank |
| 25 | [AnchorWeave](https://arxiv.org/abs/2602.14941v1) | Y | Return | Partial revisit PSNR |
| 26 | [ViewCrafter](https://arxiv.org/abs/2409.02048v1) | Y | View | RE10K hard-view LPIPS |
| 27 | [GEN3C](https://arxiv.org/abs/2503.03751v1) | Y | View | RE10K single-image PSNR |
| 28 | [VMem](https://arxiv.org/abs/2506.18903v3) | Y | Return | Tanks cycle LPIPS |
| 29 | [WorldMem](https://arxiv.org/abs/2504.12369v3) | N | Memory | Minecraft 600+100 LPIPS |
| 30 | [EvoWorld](https://arxiv.org/abs/2510.01183v1) | Y | Return | Unity loop LMSE |
| 31 | [Spatia](https://arxiv.org/abs/2512.15716v1) | Y | Return | WorldScore loop LPIPS-C |
| 32 | [WorldReel](https://arxiv.org/abs/2512.07821v1) | N | Quality | SpatialVid FVD |
| 33 | [WVD](https://arxiv.org/abs/2412.01821v1) | V | Geometry | Single-image 3D KPM |
| 34 | [Geo4D](https://arxiv.org/abs/2504.07961v2) | N | Geometry | Sintel depth AbsRel |
| 35 | [UniFuture](https://arxiv.org/abs/2503.13587v2) | N | Quality | nuScenes FVD |
| 36 | [TrajectoryCrafter](https://arxiv.org/abs/2503.05638v1) | P | View | iPhone novel-view LPIPS |
| 37 | [DeepVerse](https://arxiv.org/abs/2506.01103v1) | Y | Quality | 120f VBench background |
| 38 | [Aether](https://arxiv.org/abs/2503.18945v3) | N | Quality | Action VBench background |
| 39 | [VerseCrafter](https://arxiv.org/abs/2601.05138v2) | P | Motion | VerseControl4D ObjMC |
| 40 | [NeoVerse](https://arxiv.org/abs/2601.00393v2) | P | Quality | Novel-view VBench background |
| 41 | [ReCapture](https://arxiv.org/abs/2411.05003v1) | P | View | Kubric-4D PSNR |
| 42 | [ReCamMaster](https://arxiv.org/abs/2503.11647v2) | N | Pose | WebVid camera RotErr |
| 43 | [LiveWorld](https://arxiv.org/abs/2603.07145v2) | Y | Event | LiveBench return 2 VQA-Acc |
| 44 | [PERSIST](https://arxiv.org/abs/2603.03482v2) | Y | Quality | Luanti 600f FVD |
| 45 | [WorldStereo](https://arxiv.org/abs/2603.02049v1) | Y | View | Dual-memory PSNR |
| 46 | [MosaicMem](https://arxiv.org/abs/2603.17117v1) | Y | Memory | Matching-region LPIPS |

## Datasets

| Resource | Geometric information | Limitation |
|---|---|---|
| [RealEstate10K](https://google.github.io/realestate10k/) | Recovered poses, relative scale | Motion magnitude lacks a common metric unit |
| [ACID](https://infinite-nature.github.io/) | Aerial SfM, relative scale | Limited repeat coverage of a controlled event |
| [RealCam-Vid](https://github.com/ZGCTroy/RealCam-Vid) | Poses rescaled by metric depth | A scale error can affect an entire trajectory |
| [Princeton365](https://doi.org/10.1109/iccv51701.2025.00717) | Reference poses from a camera rig | A precise path supplies no action alternatives |
| [MultiCamVideo](https://doi.org/10.1109/ICCV51701.2025.01376) | Virtual cameras in a shared scene | Changing the camera replays the same action |
| [Virtual KITTI 2](https://arxiv.org/abs/2001.10773) | Virtual stereo rig, metric baseline | Variants reuse the same underlying roads |
| [KITTI odometry](https://www.cvlibs.net/datasets/kitti/eval_odometry.php) | Calibrated stereo, metric trajectory | Only 11 sequences have public training poses |
| [Waymo Open, Perception](https://waymo.com/open/about/) | Calibrated camera rig and ego pose | A logged turn gives no alternative outcome |
| [Argoverse 2, Sensor](https://www.argoverse.org/av2.html) | Ring cameras and stereo, metric frame | Observed actors respond to one driving policy |
| [CO3D](https://doi.org/10.1109/iccv48922.2021.01072) | Recovered object views | Static objects give little evidence of transitions |
| [Ego4D](https://ego4d-data.org/) | First-person views, varying sensor sets | Events can leave the only available view |

## Benchmarks

| Resource | Task | Open question |
|---|---|---|
| [Tanks and Temples](https://www.tanksandtemples.org/download/) | Reconstruct a scene from a video | Return after a scene change |
| [VBench](https://doi.org/10.1109/cvpr52733.2024.02060) | Generate clips for tailored prompts | Adherence to a calibrated path |
| [VBench-2.0](https://arxiv.org/abs/2503.21755) | Prompts testing intrinsic faithfulness | Same entity under repeated returns |
| [WorldModelBench](https://doi.org/10.52202/085713-1834) | Give an initial image and a task | Sensitivity to the time spent hidden |
| [WorldScore](https://doi.org/10.1109/iccv51701.2025.02573) | Generate successive scenes along a path | Effect of memory at fixed camera motion |
| [ViewBench](https://arxiv.org/abs/2602.07854) | Rotate and return to the initial view | Correct return under object motion |
| [StEvo-Bench](https://doi.org/10.1007/978-3-032-37258-1_8) | Hide a process by occlusion, darkness or a camera turn | Separate tracking errors from event errors |
| [LiveBench](https://arxiv.org/abs/2603.07145) | Revisit twice during scripted events | Generalization beyond the event scripts |
| [Omni-WorldBench](https://arxiv.org/abs/2603.22212) | Give a first frame and an action prompt | Attribution to a specific state update |

## Further reading

These studies offer additional mechanisms and ways of testing them. See [context.csv](evidence/context.csv) for suggested controls. They do not enter the counts above.

| Study | Status | Contribution |
|---|---|---|
| [OctWorld](https://eccv.ecva.net/virtual/2026/poster/3852) | ECCV 2026 | An adaptive octree fuses generated color and depth across chunks. |
| [PPMem](https://neurips.cc/virtual/2026/loc/sydney/poster/150672) | NeurIPS 2026 | Predicted planes are merged and rendered as depth for later chunks. |
| [WorldTrace](https://neurips.cc/virtual/2026/loc/sydney/poster/152426) | NeurIPS 2026 | Compressed context receives virtual positions within the trained range. |
| [Space-Aware World Models](https://neurips.cc/virtual/2026/loc/paris/poster/153437) | NeurIPS 2026 | A fixed scene code and a changing agent state support navigation in static layouts. |
| [WorldMemBench](https://zjureal.com/WorldMemBench/) | ICLR 2027 (author report) | Repeated visits probe static content and expected event transitions. |
| [WorldProbe](https://arxiv.org/abs/2610.39721) | Preprint | An agent selects camera actions online to probe generated scenes. |
| [Open-world evaluation](https://arxiv.org/abs/2612.45474) | Preprint | A camera orbit tests identity for familiar and unfamiliar objects. |

Related surveys cover [world models](https://doi.org/10.1145/3746449), [multimodal generative models](https://doi.org/10.1109/TPAMI.2026.3690925), [3D scene generation](https://doi.org/10.1007/s11263-026-02999-6) and [spatiotemporal consistency](https://doi.org/10.1145/3802588).

## Citation

If you find this repository or our survey useful, please consider citing:

```bibtex
@article{yang2026geometry,
  title={Geometry-consistent Video World Models: A Survey},
  author={Yang, Zida and Lu, Yihao and Wang, Liyang and Zhang, Zeyu and Shao, Ling and Tang, Hao},
  journal={Available at SSRN 7420018},
  year={2026}
}
```
---


## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=AIGeeksGroup/Awesome-GC-VWM&type=Date)](https://star-history.com/#AIGeeksGroup/Awesome-GC-VWM&Date)

---

## Contributing

We welcome contributions! Please feel free to submit a Pull Request to add new papers, correct errors, or suggest improvements.

---

**Maintained by:** [Zida Yang](https://github.com/yzd2002) and co-authors.

**Last updated:** 31 December 2026
