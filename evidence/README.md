# What does a return visit test?

This snapshot separates the state a generator reads from the outcome that a study measures. April 2026 fixes the list of designs, so reclassification compares the same 46 entries. July 2026 fixes only the original tiers for the exclusion analysis. Through 31 December 2026 we checked technical versions, publication records and selected examples that separate mechanisms or expose evaluation confounds. Adding these examples to the denominator would favor designs with readily available tests. This targeted update cannot establish the prevalence of mechanisms in the field. Measurements come from published papers, preprints or author documentation. The sensitivity analyses below use those reported values and the coded records. We did not rerun any of the surveyed video models.

## Start with one example

On the second return to the same camera pose, which version of LiveWorld does better? The answer depends on the question. These values come from [Duan et al., Table 3](https://arxiv.org/html/2603.07145v2#S4.T3), rows *w/o Event Evo.* and *Full*.

| Measure | Event evolution off | Full model | Full minus off | Preferred result |
|---|---:|---:|---:|---|
| Accuracy on scripted event questions | 13.985% | 54.620% | +40.635 percentage points | Full model |
| Background LPIPS (lower is better) | 0.315 | 0.330 | +0.015 | Event evolution off |

A [vision-language model](https://arxiv.org/html/2603.07145v2#S4.SS1.SSSx2.Px2) checks whether each video follows the script. The background comparison favors the version with the lower event score. Neither measure observes the trajectory while the object is hidden. The source gives different second-return background PSNR values in [Table 1](https://arxiv.org/html/2603.07145v2#S4.T1) and Table 3. This comparison uses only measures for which the two tables agree on the full model.

ID 43 in [records.csv](records.csv) uses the event score. The two measures above come from the same study and contribute one entry to the survey. The script checks the full-model score against the CSV and computes the two differences from the published values.

| File | Unit | Use |
|---|---|---|
| [records.csv](records.csv) | One record per method or component | Filter group, historical tier, C and task. Follow the link to the version used for the observation. |
| [systems.csv](systems.csv) | One record per ID | Read each timing with its operation, hardware, units and caveats. |
| [external_costs.csv](external_costs.csv) | Seven external runs or adaptations | Check measurements from a different team. B denotes a baseline and R an adaptation or reimplementation. |
| [context.csv](context.csv) | Seven further studies | The last column gives proposed tests. These examples are outside the fixed counts. |
| [decisions.csv](decisions.csv) | One procedure per ID | Trace the carrier, timing and configuration used to derive C. Four rows explain alternative interpretations. |
| [prefixes.csv](prefixes.csv) | Six rows from the same evaluation | Sweep all 18 observed LPIPS values over three fixed lengths. |
| [check.py](check.py) | Python 3.8 or later | Reproduce the counts, changes of outcome and failure-penalty calculation. No downloads or third-party packages are required. |

```sh
python3 check.py
```

## Which list is being counted?

The 46-row survey inventory defines the IDs. The [archived web comparison](https://github.com/AIGeeksGroup/Awesome-GC-VWM/blob/928260ca1045871b1538906d7d4acf6b4dd91077/README.md#comprehensive-method-comparison) is a different table. This comparison uses its 44 data rows, excluding other sections of the page. The match uses method names, allowing for abbreviated names, capitalization and punctuation. It makes no assumption about whether links or publication labels in the old list were correct.

| Survey ID | Method | Archived row | Archived group | Survey group |
|---|---|---:|---|---|
| 18 | UCM | 42 | With | Without |
| 20 | Causal Forcing | — | — | Without |
| 21 | World-R1 | — | — | Without |
| 22 | RELIC | 38 | With | Without |
| 24 | Infinite-World | 39 | With | Without |

In [records.csv](records.csv), `citation_key` and `original_venue` refer to the survey inventory. The three fields `web_row`, `web_name` and `web_group` refer only to the archived comparison. They are blank for IDs 20 and 21. Of the 44 common names, 41 retain the same historical grouping. Neither group column is an independent rating. The operational code C is a separate interpretation of a specific configuration.

Restricting the current coding to the 44 shared names leaves 13 retained 3D reads. Among those 13, five selected outcomes measure return fidelity and one tests a hidden event. The reward-alignment row loses its only primary example (21). This comparison changes membership only and keeps the survey grouping and all current codes fixed.

### What changes if we limit technical versions to April?

The fields `v1_date` and `version_date` in [records.csv](records.csv) give the arXiv first submission date and the date of the version linked in that row. Follow the version link to the submission history. All 46 first versions were available by 30 April 2026. This confirms availability, not the dates on which they were located or screened. Eight versions used for measurements were posted later (09, 10, 15, 18, 20, 21, 23 and 44), the latest on 30 December. Restricting the analysis to the 38 entries with a cited version dated on or before 30 April 2026 leaves 11 designs requiring a retained read, with four return outcomes and one event outcome. This restriction omits eight records. It does not reconstruct measurements from earlier drafts of those papers.

## How to check a decision

The original inventory fixes the 46 entries and their historical categories. OpenAI Codex (GPT-6) assisted with evidence extraction and drafting the revised design labels and reasons. After the matrix was fixed, two further readings by the same model explored alternative interpretations of column C. They did not change the labels, contribute to screening or provide independent validation. The [archived methods note](https://github.com/AIGeeksGroup/Awesome-GC-VWM/blob/89ee2d419411046d3ae13f7cd2ec4c7b1c76b1e2/evidence/recoding.md) records the inputs, outputs and a preliminary calculation excluded from the results. No item-level record of human verification or independent recoding of the revised labels is available. The checks below test rule application and sensitivity, not agreement between assessors.

Each row of [records.csv](records.csv) has two separate source links. Follow `design_source` to the mechanism, then check `rationale` against the code C. Follow `test_source` to the table for the selected A5 observation. Read the variant, protocol, metric, direction and value together. The two links use the same paper version. A test can cover only one part of a method. For UCM the implementation links below provide additional evidence of persistence.

For example, [Geometry Forcing, §4.3](https://arxiv.org/html/2507.07982v2#S4.SS3) predicts geometry but leaves reuse of that prediction as memory to future work. [Memory Forcing, §3.4](https://arxiv.org/html/2510.03198v1#S3.SS4) uses points to retrieve earlier observations. Both are listed under training. Only the second operation uses a retained 3D index.

### How to reproduce the read labels

[decisions.csv](decisions.csv) records a retrospective application of the rule to each of the 46 procedures. Choose a procedure before reading its score. The fields `retained` and `read` describe the relevant signal and its use, including signals confined to training or outputs. The primary link opens the design source. A second link gives additional evidence where useful.

Three fields determine the label.

* `carrier` identifies what supplies the relevant spatial information. Registered points, depth, 3D indices, voxels and Gaussians can locate surfaces or stored observations in the scene. RGB frames alone, ordinary image tokens, camera descriptors and a generic reference plane cannot establish this read.
* `reach` records where that signal matters. Training only, output only and one target query give N. A scene-specific proxy fixed in advance for a clip or path gives P, even if it varies with time. A later generation step can read stored observations, tokens or registered geometry.
* `mode` distinguishes a spatial read in the named procedure (Y) from one confined to an optional extension (V). Reading earlier images or tokens alone still gives N.

The full offline check applies these rules before comparing the result with `rule` and the C column of [records.csv](records.csv). The alternative column explains the four cases in which one or both exploratory readings by the same model differed. These are interpretations of documented procedures. The calculation tests consistency given the recorded inputs. It cannot establish that a separate human assessor would have extracted the same inputs.

### What if one assignment changes?

We reversed membership in the retained-read group for each of the 46 entries separately. Every trial changes a single membership and leaves the selected outcome fixed. The group then has 12–14 entries, four to six return tests and zero or one hidden-event test. Every trial has more return tests than event tests. The only selected event test in the full inventory comes from LiveWorld. Its membership determines whether the group contains an event test at all. This calculation cannot catch shared errors in several assignments or in the choice of outcome.

## What can be verified?

| Question | Available evidence | Limit |
|---|---|---|
| Which records enter the comparison? | Each of the 46 records has a citation key and historical classification. The web columns identify entries from an earlier list. | The lists document membership. Neither contains the original search log, screening scripts or individual exclusions. |
| Why was a method assigned a code? | The rationale and linked sources give the basis for the current interpretation. | A final label does not show how individual assessors arrived at it. |
| Which findings depend on a particular definition or example? | Run [check.py](check.py) on the six CSV files to reproduce the counts under the stated alternatives. | These calculations cannot identify missed studies or establish how reliably other readers would code the same papers. |

**Screening records.** The earlier source table lists 480 retrieved records, 412 after deduplication, 312 abstracts or project pages and 124 full texts. Adding the source rows reproduces these figures. There are no item lists to verify these stages or to assign any entry to a search channel. Only the retained total of 46 can also be counted from named entries and distinct citation keys. The difference of 78 is arithmetic. No list of those exclusions is available. We could not locate the paired decisions, joint counts or disagreement log in the submission files or the repository history. We have removed the account of independent screening and coding by two authors followed by joint resolution, both estimates of Cohen’s κ, the five-axis macro F1 and the disagreement analysis. We also correct the earlier statement that the original decision matrix, rationales, logs, scripts, versioned bibliography, overlap matrix and frozen snapshots were public. We retained the existing 46 entries without repeating the screening. These records cannot establish agreement between assessors or identify which full texts were excluded.


## How to read the codes

A1 describes geometry, A2 the control input and granularity, A3 retention, A4 dynamics and A5 one reported test. Group and tier reproduce historical assignments. Tier 1 recorded peer-reviewed work with supporting artifacts, Tier 2 accepted or reviewed work with incomplete artifacts and Tier 3 preprint or project-only records. Later publication news does not change this sensitivity analysis. The four Train- rows form one family. Each other primary diagnostic code defines a separate family. Each record counts once.

| C | Read used by the specified configuration |
|---|---|
| Y | The specified design reads retained registered geometry or a spatial index across steps. A pose query returning registered depth qualifies. |
| N | No such read in this configuration |
| P | A proxy for a specific scene supplies a path or clip. That use does not require an ongoing map update. |
| V | Progressive reuse is an optional extension to the listed procedure. |

For UCM (18), the [history loop](https://github.com/HumanAIGC/UCM/blob/8fb7a26905baccb608f5e2599c516d61adf9176f/ucm/pipeline.py#L583-L642) retains and retrieves depth and the [projection](https://github.com/HumanAIGC/UCM/blob/8fb7a26905baccb608f5e2599c516d61adf9176f/ucm/pipeline.py#L356-L367) uses the stored geometry. This qualifies even though camera overlap selects the frames.

## Which designs count?

Choose the procedure first. Trace what is stored and which later step reads it. The selected outcome (A5) may come from another mode of the same system. It does not determine the design label (C). **13 of 46 designs** have a retained 3D read in the configuration listed. This is a count of designs. We did not inspect execution traces for the 46 tests.

The three view-synthesis outcomes in Y illustrate how to read the two columns together.

| Design and source | What the selected test tells us |
|---|---|
| [ViewCrafter (26), §III-D](https://arxiv.org/html/2409.02048v1#S3.SS4) projects generated views into a cloud for use on the next move. | The [hard-view LPIPS](https://arxiv.org/html/2409.02048v1#S3.T1) measures image fidelity. It leaves the use of the enlarged cloud on a later move unspecified. |
| [GEN3C (27), Appendix A.1](https://arxiv.org/html/2503.03751v1#A1.SS1) renders the updated 3D cache for the next chunk. | The [single-image PSNR](https://arxiv.org/html/2503.03751v1#S5.T1) does not establish that generation crossed a chunk boundary. |
| [WorldStereo (45), §§3.2–3.3](https://arxiv.org/html/2603.02049v1#S3.SS2) uses a global map and stereo references. | The [memory ablation](https://arxiv.org/html/2603.02049v1#A2.T5) compares a global map alone with the full design. Adding stereo raises PSNR from 17.45 to 18.40 dB while rotation error rises from 0.699 to 0.748. |

The table below uses the original tiers for all 46 entries. Each Y design contributes one selected outcome. The last row pools the first two tiers for the survey’s sensitivity analysis.

| Historical sample | Entries | Y | Return | View | Memory | Quality | Event |
|---|---:|---:|---:|---:|---:|---:|---:|
| Full inventory | 46 | 13 | 5 | 3 | 2 | 2 | 1 |
| Tier 1 | 27 | 4 | 2 | 2 | 0 | 0 | 0 |
| Tier 2 | 8 | 2 | 0 | 0 | 0 | 1 | 1 |
| Tier 3 | 11 | 7 | 3 | 1 | 2 | 1 | 0 |
| Tiers 1–2 | 35 | 6 | 2 | 2 | 0 | 1 | 1 |

Three of the five return outcomes in Y occur in the historical Tier 3. The selected event outcome comes from LiveWorld in Tier 2. Later publication changes do not alter these historical groups.

Run `python3 check.py --design-only` in this directory using [records.csv](records.csv) alone. The full command `python3 check.py` checks all six CSV files offline.

## What changes when we choose a different outcome?

For each entry we select one outcome from the developers’ own study. Eight experiments use a return path. [AnchorWeave (25), §4.1](https://arxiv.org/html/2602.14941v1#S4.SS1) calls its test a partial revisit. Of 70 sampled frames, 21 supply context and 49 are targets. It requires no closed path. For [LiveWorld (43), Table 1](https://arxiv.org/html/2603.07145v2#S4.T1), we select the second same-pose event score (54.620% VQA accuracy). The study also reports first-return background PSNR at the same pose (20.071 dB). Each alternative below changes only one choice.

| Outcome rule | Return in Y | Return in N | All Return | All Event |
|---|---:|---:|---:|---:|
| Selected outcomes | 5 | 4 | 9 | 1 |
| Require a return path and exclude 25 from Return | 4 | 4 | 8 | 1 |
| Use background PSNR for 43 | 6 | 4 | 10 | 0 |
| Use the LiveWorld team’s event result for Spatia (31) | 4 | 4 | 8 | 2 |

The last row changes the source as well as the outcome. [Spatia, Table 6](https://arxiv.org/html/2512.15716v1#S4.T6) reports loop LPIPS-C of 0.259 after six clips. [LiveWorld, Table 1](https://arxiv.org/html/2603.07145v2#S4.T1) reports 14.655% on event questions for its own implementation of Spatia at the second same-pose return. Taking the latter result instead moves ID 31 from Return to Event. Both Event entries then come from the LiveWorld study. The two metrics answer different questions.

## Which records change groups?

The next comparison keeps the primary outcomes fixed. [WVD (33), §4.3](https://arxiv.org/html/2412.01821v1#S4.SS3) describes a growing point union. Joint RGB and XYZ prediction can finish without the progressive extension, so the matrix marks it V. Specifying the extension would add one Y. [NeoVerse (40), Fig. S2](https://arxiv.org/html/2601.00393v2#A8.F2) reconstructs an enlarged scene from generated video in an image-to-world example. The selected recapture configuration uses a fixed scene from source video.

| Definition | Count | Shared with the historical With group | Added | Removed | Selected return tests in this group |
|---|---:|---:|---:|---:|---:|
| Y only | 13 | 10 | 3 | 11 | 5 |
| Also count the progressive uses of 33 and 40 | 15 | 12 | 3 | 9 | 5 |
| Count all Y, P and V | 21 | 15 | 6 | 6 | 5 |

The broad definition and the historical assignment both count 21 records. Only 15 are shared. IDs 08, 09, 11, 12, 18 and 25 enter, while 29, 32, 34, 35, 38 and 42 leave. The difference reflects the two definitions of a cache.

## When does the price of a failed reconstruction change the decision?

[ViCoDR, Table 4](https://arxiv.org/html/2511.18991v2#S5.T4) reports DL3DV rotation errors of 2.119 for CameraCtrl and 2.023 with ViCoDR, with recovery rates of 63.4% and 69.1%. [Appendix B.3](https://arxiv.org/html/2511.18991v2#A2.SS3) assigns a penalty of 4.3 for failure. Suppose each sequence has equal weight and the same reconstructions succeed as before. Replacing the cost per failure with p gives the following approximate difference in means.

    ViCoDR minus CameraCtrl = (2.023 − 2.119) + [(1 − 0.691) − (1 − 0.634)] × (p − 4.3)
                            = −0.096 − 0.057 × (p − 4.3)

At p = 2, CameraCtrl has the lower error by about 0.035. At p = 4.3, ViCoDR has the lower error by 0.096. The scores cross near p = 2.6, subject to rounding of the source values. [Table A6](https://arxiv.org/html/2511.18991v2#A2.T6) restricts the sample to common successes, giving 0.725 and 0.773 respectively. Assigning zero cost to a failure would still keep all sequences in the denominator.

## How much depends on a single case?

The original tier filter retains six Y designs among 35 entries, all in the historical With group. Restricting membership to the 44 names in the archived web table retains all 13. See the breakdown [by tier](README.md#which-designs-count) and the [name crosswalk](README.md#which-list-is-being-counted).

The following three examples illustrate how a single historical label can hide a second mechanism. The table separates what is used at inference from what the selected test measures.

| ID | Method and design source | Why this read code? | Selected observation and source |
|---|---|---|---|
| 18 | [UCM](https://arxiv.org/html/2602.22960v2#S4.SS1) | Y. The pipeline selects past views and retrieves depth for position warping. | [Cycle LPIPS with 20 retrieved views](https://arxiv.org/html/2602.22960v2#S5.T2) · 0.09 |
| 21 | [World-R1](https://arxiv.org/html/2604.24764v4#S4.SS3) | N. A fitted reconstruction supplies a training reward. The generator does not query it on return. | [PSNR against the fitted rendering (dB)](https://arxiv.org/html/2604.24764v4#A4.T6) · 26.32 |
| 46 | [MosaicMem](https://arxiv.org/html/2603.17117v1#S2.SS2) | Y. A later viewpoint retrieves features from patches lifted into 3D. | [LPIPS on matching regions](https://arxiv.org/html/2603.17117v1#S4.T1) · 0.11 |

Omitting all three leaves 11 retained reads in 43 records, two in the historical Without group. Among the 11, four selected outcomes measure return fidelity and one tests an event. The Train-Rew and Hyb. Patch rows lose their only primary examples.

These checks hold all other codes and selected tests fixed. The script compares paper identifiers offline. Use the links to check whether each interpretation fits the configuration in the source.

## Costs and coverage

Of 46 records, 34 have a time or rate for at least one operation. For RealCam-I2V (08), de Almeida et al. report 9.8 s for inference on KITTI in [Pixel-to-4D, Table 1](https://arxiv.org/html/2601.00678v1#S3.T1). The device, timed frame count and included stages are unspecified. The 16-pose example from the RealCam-I2V paper cannot be used to infer throughput from this timing.

For [Context as Memory (13), Table 2](https://arxiv.org/html/2506.03141v2#S4.T2), “20 ctx” means 20 context frames, with throughput of 0.97 fps. At 30 frames, throughput drops to 0.79 fps. LPIPS falls from 0.3414 to 0.3319 against generated history but rises from 0.3003 to 0.3137 in the ground-truth protocol. The ground-truth protocol also uses rendered UE5 views as context. [UCM, Table 3](https://arxiv.org/html/2602.22960v2#S5.T3) reports 2.86 s/frame for its own adaptation of Context as Memory on 561-frame rollouts, a separate timing.

NR means that no suitable value was located in the checked sources. N/A marks an inapplicable quantity. The span column includes settings, examples, view counts and evaluations. ID 15 gives a denoising time separately from a default output length. ID 33 shows six views. ID 38 pairs a reconstruction rate with a separate prediction default. None of these quantities establishes a common stability limit. A device count alone cannot establish a training cost. GPU capacity is distinct from measured use. For IDs 07, 28 and 36 the main time and memory entries come from different runs. Use the paired observations in external_costs.csv when discussing those runs. Even there, only 07 and 28 share the same reported protocol. For 27, 29 and 40 the sources also do not establish a matched time and memory pair. Reconstruction-only costs and memory preparation are labeled separately.


## Which reported prefixes meet a common error ceiling?

[The LIVE study, Table 1](https://arxiv.org/html/2602.03747v1#S4.T1) compares six methods on RealEstate10K. [prefixes.csv](prefixes.csv) contains every row and all three fixed lengths. GF denotes Geometry Forcing. CameraCtrl, GF and LIVE correspond to inventory IDs 04, 10 and 19. The other rows are comparators in this study. We exclude the open-ended group of at least 256 frames because it has no unique duration.

For a ceiling on reported LPIPS, keep the longest prefix in the sequence 64, 128, 200 that meets the ceiling at every checkpoint through that prefix. Below 0.2215 no row qualifies. The 18 distinct observed values cover every change in the result. Each interval includes its left endpoint and excludes the next cutoff. The script prints the full sweep.

The tightest ceiling all six meet at 64 frames is 0.3829. At that ceiling LIVE reaches 128 frames and the other five reach 64. At 0.4190 LIVE reaches 200 and both GF and NFD-DF reach 128. Only LIVE reaches 128 for ceilings in [0.3298, 0.3922) and only LIVE reaches 200 in [0.4163, 0.4956). These are retrospective comparisons of reported averages. The paper does not supply the joint run histories required to calculate the fraction passing all checkpoints. No individual stability limit or causal advantage follows from this comparison.

A complementary example uses individual video counts. In the [multi-view GloMo-Bench camera check](https://arxiv.org/pdf/2612.45392v1#page=22), 35 of 160 LiveWorld videos failed. Thus 125/160 passed this camera test for a fixed workload of 260 frames per video. The count does not show when a failure occurred or whether the same videos met a joint set of criteria.
