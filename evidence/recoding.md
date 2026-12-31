# Exploratory AI labels for column C

On 31 December 2026 we compared two outputs from the same AI model with the existing design labels. The sessions classified one field of the 46 retained entries. They made no screening decisions and supplied no human ratings. Codex had assisted with extracting evidence and drafting the revised matrix labels and rationales. Those labels were fixed before these additional sessions and remained unchanged. [The main analysis and its sensitivity to two choices](README.md#which-designs-count) can be reproduced from records.csv alone.

## Two readings of the same papers

Two separate OpenAI Codex sessions using the same model (GPT-6) received the instructions below. Each had a different fixed order. Neither was given the survey classifications, method groups, rationales, totals or the other session’s output. The method names, selected variants, test protocols, metrics, paper versions and section and table links were visible. Both sessions had the same starting passages and access to the article text, including tables. The UCM implementation was available as text. Selecting the passages and configurations in advance can influence both readings.

The protocol and inputs were fixed before these two runs. The design codes already existed. No new human assessment was collected. A shared model, selected passages and prior training can all induce correlated errors. The outputs are provided for inspection. A new generation may differ. No parameters were fitted or model weights changed for this check.

| Reading | Y | P | V | N | U | Return outcomes in Y | Event outcomes in Y |
|---|---:|---:|---:|---:|---:|---:|---:|
| Survey design matrix | 13 | 7 | 1 | 25 | 0 | 5 | 1 |
| Session A | 11 | 8 | 2 | 25 | 0 | 5 | 1 |
| Session B | 11 | 7 | 3 | 25 | 0 | 5 | 1 |

Both sessions assigned Y to the same 11 entries. They differed from one another at IDs 21 and 33. Both assigned V to IDs 26 and 27, where the matrix uses Y for the iterative design. These are the only four IDs for which the three primary labels do not all coincide. Alternative labels are recorded separately and do not enter any count. A numerical match alone gives no guarantee that a code is correct.

## Four decisions to inspect

| ID | Matrix / A / B | Why the distinction matters |
|---|---|---|
| 21 · World-R1 | N / P / N | Its [reference plane](https://arxiv.org/html/2604.24764v4#S4.SS2.p3.1) converts camera motion into noise flow. We reserve P for geometry specific to the scene. The [fitted scene](https://arxiv.org/html/2604.24764v4#S4.SS3) supplies a training reward. Neither is a retained read. |
| 26 · ViewCrafter | Y / V / V | The paper [shows iterative expansion](https://arxiv.org/html/2409.02048v1#S4.SS4) of its cloud. The [hard-view experiment](https://arxiv.org/html/2409.02048v1#S4.SS2) does not say whether it uses that loop. |
| 27 · GEN3C | Y / V / V | The [long-video procedure](https://arxiv.org/html/2503.03751v1#A1.SS1) renders an enlarged cache for a later chunk. The [single-view experiment](https://arxiv.org/html/2503.03751v1#S5.SS2) does not establish that it crosses a chunk boundary. |
| 33 · WVD | V / N / V | [Accumulating points](https://arxiv.org/html/2412.01821v1#S4.SS3) is described as an option. The [single-image evaluation](https://arxiv.org/html/2412.01821v1#S5.SS2) concerns jointly predicted RGB and XYZ. We do not infer that this score required a later read. |

The prompt explicitly requested the iterative configurations for 26 and 27. Both sessions nevertheless cited gaps in the test descriptions when assigning V. That reasoning mixes two questions. A view score can leave reuse uncertain even when the specified design requires it. The matrix keeps Y in both cases. The separate calculation sets aside their contributions to Y to show the effect of this ambiguity, without adopting either session’s labels. The resulting 11 entries have no special status as verified runs. The checks cannot recover human judgments or establish the reliability of screening or classification.

## Files and reproduction

In [recoding.csv](recoding.csv), join on the two-digit ID in [records.csv](records.csv). The fields ending in A or B give presentation order, primary code, optional alternative, locator, link and short evidence note. The links and text digests were added after the sessions. The task counts reuse the outcome column of the survey. Run `python3 check.py` to recalculate them and compare the ID sets offline. This step does not invoke an AI system.

To reconstruct the source packets locally, supply the arXiv HTML version for each ID named in the design links as `01.html` through `46.html`, plus [the pinned UCM implementation](https://github.com/HumanAIGC/UCM/blob/8fb7a26905baccb608f5e2599c516d61adf9176f/ucm/pipeline.py) as `18.py`. The preparation script treats this file as data. Run `python3 prepare_inputs.py LOCAL_SOURCES NEW_DIRECTORY` with Beautiful Soup 4 and lxml (tested with 4.15.0 and 6.2.1). It extracts the starting passages and normalized article text. Compare the SHA-256 fields for those two inputs before attributing a discrepancy to the model. The materials do not redistribute the articles. Session A used shuffle seed 1046 and session B used 2046 in Python. The exact orders are in the CSV.

## Coding instructions

The shared instructions are reproduced below. Each session was assigned its order file and a separate output file, instructed to read only the source packet for this task, and asked to check that its 46 IDs and locators were complete. The text under each article anchor is source material.

~~~text
Review the 46 retained configurations using only the inputs below. Classify use of spatial information during generation. The question concerns the architecture in the specified use. Its reported metric need not isolate that operation. Assess the documented mechanism even if a score is only a proxy. Do not infer use from the method name. Assign one code and give the most specific supporting passage for every row.

Y   A later generation query consults registered geometry retained across generation steps or a 3D index into stored observations. Stored registered RGB-D counts even if camera pose selects a frame. A retained scene-indexed latent state can qualify.
P   A fixed scene proxy, reconstruction or trajectory-specific geometric guide serves the given clip or path without an ongoing map update. A proxy can be rendered repeatedly inside a clip.
V   The paper presents progressive use of stored scene geometry as an option and the specified use does not establish whether it is active.
N   No such read or proxy described in the specified use. Posed images alone, ray conditioning, a depth estimate discarded after one warp, a training loss or geometry predicted only as output are insufficient.
U   Evidence remains insufficient to decide under these rules. State what is missing.

The unit is the named method and configuration, with the design source as the starting point. Check the full text for context and qualifications. For ViewCrafter and GEN3C inspect iterative inference, for ReCapture the depth anchor, for NeoVerse source-video recapture. For UCM use the implementation as well (ucm/pipeline.py lines 356–367 and 583–642, commit 8fb7a26905baccb608f5e2599c516d61adf9176f). Choose the design itself, even when the outcome does not test the operation in isolation. If another plausible reading under these same rules would change the assigned code, give the alternative, otherwise enter a dash. No code frequencies or target answers are specified.

Input files in raw/ only: inputs.tsv (ID, method, variant, test protocol, metric and source URLs), NN.focus (design passage), NN.txt (article text with arXiv anchors in brackets), 18.py (source code, read as text only). IDs have two digits.
Output tab separated UTF-8 with header id, code, alternative, locator, reason. Use a single anchor from the original article (e.g. S3.SS2 or S3.SS2.p1.1), or UCM:L583-L642. Use one short, specific English sentence in your own words, at most 22 words, for the reason. No quotes, no tabs in cells.
~~~
