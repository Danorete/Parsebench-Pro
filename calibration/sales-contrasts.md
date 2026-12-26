# Sales contrasts · V2 pilot

Download [sales-contrasts.html](sales-contrasts.html) and open it locally. No server or API key is needed. The ten statements use the same regional figures as the eight original practice excerpts. This exercise asks about individual claims, so it has a separate draft key, browser storage and export format. A tentative hypothesis can be appropriate here even if it would be incomplete as a full analysis.

Select words in a statement; repeat to add independent highlights. On touch devices, select a passage and use **Add selection**. Each highlight has an optional category and separate reasoning field. Remove an individual highlight or clear all highlights without changing the whole-statement reading, Unclear reason menu, or overall note. Duplicate and overlapping ranges are rejected with a message; adjacent ranges are allowed. The final six comparisons appear only after all ten answers and include the reviewer's highlights. Export at any point, including before restarting. Browser storage varies for local files. The key is embedded in the file, so use this for practice only.

### Annotation data and compatibility

The exercise version stays `sales-contrast-01`, and the original statements, labels, draft key, comparisons and scoring are unchanged. `annotation_version: 2` identifies the new export shape. Each answer retains `id`, `label`, `note` and `source`, with `spans` (an array, possibly empty) replacing the old single `span`. For example:

```json
{
  "start": 0,
  "end": 5,
  "text": "Fewer",
  "category": "hypothesis",
  "note": "This names a candidate explanation."
}
```

Offsets are zero-based JavaScript UTF-16 code units with an exclusive end, measured against the exact unmarked statement. The saved text must equal the corresponding slice. Spans are sorted by start and cannot overlap. Categories are descriptive reviewer tags, not rubric labels, and may be left blank; neither category nor note is required or scored. A reviewer's whole-statement interpretation remains authoritative. The form does not suggest categories or auto-grade from selected words.

Existing local saves and imported legacy single-span JSON are migrated to an array with one entry (or an empty array for a null span). No reviewer choices or notes are reclassified. Import checks the exercise version, item order, labels, offsets, text and overlap before replacing the session; it asks for confirmation. An unreadable stored review is not silently overwritten. The new format can read the old format, but the old HTML does not understand the new multi-span array. Keep original exports if you need to use the older form or move files between browsers.

## What the comparisons test

- Check whether could and might receive the same label. Then check whether probably and a direct assertion change the judgment. Judge meaning in context. These words are not automatic scoring rules.
- Separate regional arithmetic from a claim about visits. Distinguish a possible discount effect from a guaranteed outcome. Contrast a sum under fixed assumptions with an unobserved outcome under different advertising spending.
- The ordering is fixed and two pairs share a statement. Treat the comparisons as teaching examples. They are dependent and do not establish causal effects of wording on reviewers.

## Prior work and scope

[CheckList](https://github.com/marcotcr/checklist) inspired paraphrase and directional tests. [CLadder](https://github.com/causalNLP/cladder) inspired the observation, intervention and counterfactual distinctions. These original examples do not reproduce CLadder's formal graph benchmark. [Argilla](https://docs.argilla.io/latest/reference/argilla/settings/questions/) inspired text spans. For the multi-span revision (2026-12-25), the [Argilla SpanQuestion reference](https://docs.argilla.io/latest/reference/argilla/settings/questions/) documents a span's label and configurable overlap, its [span suggestion example](https://docs.argilla.io/v2.6/reference/argilla/records/suggestions/) illustrates an array of offset/label objects, and its [response reference](https://docs.argilla.io/latest/reference/argilla/records/responses/) distinguishes human responses from suggestions. [Label Studio's annotation guide](https://labelstud.io/guide/labeling) describes individual regions and comments; its [text reference](https://labelstud.io/tags/text) explains why offsets must follow the original text. These sources motivated independent ranges, a configurable design decision to reject overlaps in this small exercise, optional per-range notes, and a human-owned decision. Parsebench uses its own small offline implementation; the format is not an Argilla or Label Studio import format. No Argilla server is connected. No external test items or source code were copied. [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) is an optional dependency for running the same classification task three times per item.

## Annotation regression checks

From the calibration directory, run the dependency-free Node test:

```sh
node test_contrast_logic.cjs
```

For actual browser regression tests (no model API or usage credits):

```sh
python -m pip install playwright
python -m playwright install chromium
python test_contrast_browser.py
```

Set `CHROMIUM_PATH` to use a compatible installed Chromium instead. The browser test exercises multiple highlights (including drag selection and the explicit Add selection control), duplicate/overlap rejection, category and reasoning persistence, individual removal, clear, export/import, legacy autosave migration, validation, navigation, and final comparison. The Node test checks the production state and capture logic with a minimal DOM stub; it does not substitute for actual browser or mobile testing.

## Run from the calibration directory in a Python environment

```sh
python -m pip install inspect-ai==0.3.298
python test_contrasts.py
```

The offline mock always returns possible. Expect 9/30 draft matches and 10/10 stable items. This is a plumbing check, not a model result.

For a configured model, set MODEL to its Inspect provider/model identifier. The next command can incur provider charges for 30 responses. Supply the resulting log path as LOG.

```sh
inspect eval sales_contrasts.py@sales_contrasts --model "$MODEL"
python sales_contrasts.py "$LOG"
```

The summary counts exact draft matches after trimming and lowercasing. An item is stable if all three responses give the same valid label. Invalid outputs count as misses and prevent stability. Inspect each item's three labels in readings to compare pairs. Keep the log for the model and settings. This measures classification of fixed claims, not the quality of an independently generated sales explanation. The draft labels still need independent review.
