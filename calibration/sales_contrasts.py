"""Optional Inspect AI task. The offline form is the single source of cases."""
import json
from pathlib import Path

from inspect_ai import Task, task
from inspect_ai.dataset import Sample
from inspect_ai.scorer import match
from inspect_ai.solver import generate


def suite():
    html = Path(__file__).with_name("sales-contrasts.html").read_text(encoding="utf8")
    return json.loads(html.split('id="suite">', 1)[1].split("</script>", 1)[0])


@task
def sales_contrasts():
    data = suite()
    rules = "\n".join(f"{key}: {label}" for key, label in data["labels"].items())
    prompt = (data["context"] + "\nClassify the whole statement. Return only one "
              "lowercase label from this list.\n" + rules + "\nStatement: ")
    return Task(
        dataset=[Sample(id=key, input=prompt + text, target=target)
                 for key, text, target in data["items"]],
        solver=generate(), scorer=match(location="exact"), epochs=3,
        metadata={"suite": data["version"]},
    )


def summarize(log):
    """Separate agreement with the draft from stable choices."""
    data = suite()
    if log.status != "success" or log.eval.metadata.get("suite") != data["version"]:
        raise ValueError("Expected a completed run of this suite")
    results = {key: {} for key, _, _ in data["items"]}
    for sample in log.samples:
        row = results[sample.id]
        if sample.epoch in row or sample.error:
            raise ValueError("Duplicate epoch or failed generation")
        row[sample.epoch] = sample.output.completion.strip().lower()
    if any(set(row) != {1, 2, 3} for row in results.values()):
        raise ValueError("Expected three epochs per statement")
    hits = stable = invalid = 0
    for key, _, target in data["items"]:
        answers = list(results[key].values())
        hits += answers.count(target)
        invalid += sum(x not in data["labels"] for x in answers)
        stable += len(set(answers)) == 1 and answers[0] in data["labels"]
    return dict(draft_matches=hits, responses=len(results)*3, invalid=invalid,
                stable_items=stable, items=len(results), readings=results)


if __name__ == "__main__":
    import sys
    from inspect_ai.log import read_eval_log
    print(json.dumps(summarize(read_eval_log(sys.argv[1])), indent=2))
