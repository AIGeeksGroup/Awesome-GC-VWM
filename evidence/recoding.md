# Record of AI use after the design matrix was fixed

On 31 December 2026 two further sessions of OpenAI Codex (GPT-6) explored how the same evidence could lead to different readings of column C. The same model had helped extract source evidence and draft labels and reasons. Shared inputs and model errors preclude independent validation. Neither session screened papers, changed the matrix or measured agreement between people.

## Why these two cases came up

At least one primary label differed from the matrix for four entries (21, 26, 27 and 33). Only 26 and 27 changed membership in Y. For both, the two runs treated a gap in the selected test as grounds for calling a required step in the iterative design optional. The main matrix classifies the specified design. The table below gives all four cases.

During drafting we explored the effect of setting aside just those two Y labels. With all 46 entries retained, 11 of the 13 Y designs remained. Both tests measure view synthesis, so the return and event totals were unchanged by construction. This was a post hoc illustration based on the primary labels only. It gives no information about whether a read ran in the other experiments. We excluded it from the survey findings. The [published design counts](README.md#which-designs-count) instead cover all 13 designs and the original evidence tiers.

## Materials

The sessions received the same selected passages and article texts in different orders. Each could see the method, variant, test protocol, metric and paper version, including links to the design and results. Neither saw the matrix labels or the other session’s output. Selecting the procedures and source passages in advance can influence both readings. The instructions at the end of this file and the input digests were fixed before the two runs. A new generation may differ.

## Four cases where the labels differed

| ID | Matrix / A / B | Why the distinction matters |
|---|---|---|
| 21 · World-R1 | N / P / N | Its [reference plane](https://arxiv.org/html/2604.24764v4#S4.SS2.p3.1) converts camera motion into noise flow. We reserve P for geometry specific to the scene. The [fitted scene](https://arxiv.org/html/2604.24764v4#S4.SS3) supplies a training reward. Neither is a retained read. |
| 26 · ViewCrafter | Y / V / V | The paper [shows iterative expansion](https://arxiv.org/html/2409.02048v1#S4.SS4) of its cloud. The [hard-view experiment](https://arxiv.org/html/2409.02048v1#S4.SS2) does not say whether it uses that loop. |
| 27 · GEN3C | Y / V / V | The [long-video procedure](https://arxiv.org/html/2503.03751v1#A1.SS1) renders an enlarged cache for a later chunk. The [single-view experiment](https://arxiv.org/html/2503.03751v1#S5.SS2) does not establish that it crosses a chunk boundary. |
| 33 · WVD | V / N / V | [Accumulating points](https://arxiv.org/html/2412.01821v1#S4.SS3) is described as an option. The [single-image evaluation](https://arxiv.org/html/2412.01821v1#S5.SS2) concerns jointly predicted RGB and XYZ. We do not infer that this score required a later read. |

## Files and reproduction

[recoding.csv](recoding.csv) preserves the two outputs by ID in [records.csv](records.csv). Fields ending in A and B give presentation order, label, alternative, locator, source link and reason. Links and text digests were added after the sessions. [prepare_inputs.py](prepare_inputs.py) reconstructs the packets from local sources. The analysis script does not require these files.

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
