# Sales contrasts · V2 pilot

Download [sales-contrasts.html](sales-contrasts.html) and open it locally. No server or API key is needed. The ten statements use the same regional figures as the eight original practice excerpts. This exercise asks about individual claims, so it has a separate draft key, browser storage and export format. A tentative hypothesis can be appropriate here even if it would be incomplete as a full analysis.

Select a phrase to mark it. One optional highlight per statement is stored as text and zero-based UTF-16 offsets with an exclusive end. Unclear opens a reason menu. The final six comparisons appear only after all ten answers. Export before restarting. Browser storage varies for local files. The key is embedded in the file, so use this for practice only.

## What the comparisons test

- Check whether could and might receive the same label. Then check whether probably and a direct assertion change the judgment. Judge meaning in context. These words are not automatic scoring rules.
- Separate regional arithmetic from a claim about visits. Distinguish a possible discount effect from a guaranteed outcome. Contrast a sum under fixed assumptions with an unobserved outcome under different advertising spending.
- The ordering is fixed and two pairs share a statement. Treat the comparisons as teaching examples. They are dependent and do not establish causal effects of wording on reviewers.

## Prior work and scope

[CheckList](https://github.com/marcotcr/checklist) inspired paraphrase and directional tests. [CLadder](https://github.com/causalNLP/cladder) inspired the observation, intervention and counterfactual distinctions. These original examples do not reproduce CLadder's formal graph benchmark. [Argilla](https://docs.argilla.io/latest/reference/argilla/settings/questions/) inspired text spans. No Argilla server is connected. No external test items or source code were copied. [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) is an optional dependency for running the same classification task three times per item.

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
