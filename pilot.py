"""Offline sales-001 pilot. No credentials, network requests or automated judging."""
import argparse
import hashlib
import json
import random
import secrets
from datetime import datetime, timezone
from pathlib import Path

from check import validate

ROOT = Path(__file__).resolve().parent
CASE = ROOT / "benchmarks/sales-001.json"


METHODOLOGY = "sales-001-v1.0"
RUBRIC = 3


def protocol():
    files = ("benchmarks/sales-001.json", "docs/pilot.md", "pilot.py", "check.py")
    texts = {name: (ROOT / name).read_text(encoding="utf-8") for name in files}
    return dict(version=METHODOLOGY, rubric=RUBRIC, digest=digest(texts))


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, allow_nan=False).encode()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, data):
    with path.open("x", encoding="utf-8") as out:
        json.dump(data, out, indent=2, ensure_ascii=False, allow_nan=False)
        out.write("\n")


def schedule(seed):
    order = [0, 1, 2] * 3
    random.Random(seed).shuffle(order)
    return order


def prompt(case, index):
    table = json.dumps({k: case[k] for k in ("currency", "rows")}, indent=2)
    return case["prompts"][index] + "\n\n" + table + "\n"


def init(folder, model, settings, seed):
    case = read(CASE)
    validate(case)
    if not model.strip() or not settings.strip():
        raise ValueError("Record a model and settings first.")
    order = schedule(seed)
    plan = dict(protocol=protocol(), model=model, settings=settings, seed=seed, order=order,
                created=datetime.now(timezone.utc).isoformat(), case=digest(case))
    folder.mkdir(parents=True, exist_ok=False)
    save(folder / "plan.json", plan)
    for i, p in enumerate(order, 1):
        message = prompt(case, p)
        (folder / f"{i}.txt").write_text(message, encoding="utf-8")
        save(folder / f"{i}.json", dict(status="pending", response="", utc=None,
             served_model=None, seconds=None, tokens=None, cost_usd=None))


def prepare(folder):
    plan = read(folder / "plan.json")
    if "protocol" in plan and plan["protocol"] != protocol():
        raise ValueError("Protocol changed. Restore the original methodology revision.")
    case = read(CASE)
    if plan["case"] != digest(case) or plan["order"] != schedule(plan["seed"]):
        raise ValueError("Changed case or invalid schedule.")
    attempts = [read(folder / f"{i}.json") for i in range(1, 10)]
    for i, a in enumerate(attempts, 1):
        if (folder / f"{i}.txt").read_text(encoding="utf-8") != prompt(case, plan["order"][i-1]):
            raise ValueError(f"Changed prompt {i}.")
        if a["status"] not in ("answer", "refusal", "timeout", "error"):
            raise ValueError(f"Attempt {i} pending or invalid.")
        if not isinstance(a["response"], str) or (a["status"] == "answer" and not a["response"].strip()):
            raise ValueError(f"Check response {i}.")
        if not a["utc"] or datetime.fromisoformat(a["utc"]).utcoffset() != timezone.utc.utcoffset(None):
            raise ValueError(f"Record UTC time for {i}.")
        for k in ("seconds", "tokens", "cost_usd"):
            v = a[k]
            if v is not None and (type(v) not in (int, float) or v < 0 or (k == "tokens" and type(v) != int)):
                raise ValueError(f"Invalid {k} for {i}.")
    return plan, attempts, digest([plan, attempts])


def blind(folder):
    plan, attempts, fingerprint = prepare(folder)
    rubric = RUBRIC if "protocol" in plan else 2
    indices = [i for i, a in enumerate(attempts) if a["status"] == "answer"]
    secrets.SystemRandom().shuffle(indices)
    packet, mapping = {}, {}
    for i in indices:
        code = secrets.token_hex(8)
        mapping[code] = i
        packet[code] = dict(response=attempts[i]["response"], January=None, February=None,
                            largest_decline=None, evidence_label=None, notes="")
        if rubric == RUBRIC:
            packet[code]["additional_facts"] = None
    save(folder / "key.json", dict(mapping=mapping, fingerprint=fingerprint, rubric=rubric))
    save(folder / "review.json", packet)


MEASURES = ("numerical_accuracy", "evidence_based_reasoning", "overall_reliability")


# A human reads the full response. No keyword determines whether a claim is supported.
EVIDENCE = {
    "limits_only": True,
    "open_hypothesis": True,
    "missing_limit": False,
    "unsupported_likelihood": False,
    "unsupported_fact": False,
}


def evidence_check(row, rubric):
    if rubric == 1:
        if "evidence_label" in row or type(row.get("evidence_limit")) is not bool:
            raise ValueError("Expected a completed legacy evidence review.")
        return row["evidence_limit"]
    label = row.get("evidence_label")
    if "evidence_limit" in row or not isinstance(label, str) or label not in EVIDENCE:
        raise ValueError("Choose one evidence_label from the pilot guide.")
    return EVIDENCE[label]


def grade(row, facts, rubric):
    checks = {k: row[k] == v for k, v in facts.items()}
    checks["evidence_limit"] = evidence_check(row, rubric)
    if rubric == RUBRIC:
        status = row.get("additional_facts")
        if status not in ("none", "supported", "unsupported"):
            raise ValueError("Review additional factual claims before reporting.")
        checks["additional_facts"] = status != "unsupported"
    numbers = checks["January"] and checks["February"]
    reasoning = checks["largest_decline"] and checks["evidence_limit"]
    reasoning = reasoning and checks.get("additional_facts", True)
    return dict(checks=checks, evidence_label=row.get("evidence_label"),
                additional_facts=row.get("additional_facts"), numerical_accuracy=numbers,
                evidence_based_reasoning=reasoning, overall_reliability=numbers and reasoning)


def summarize(trials):
    measures = {}
    for name in MEASURES:
        results = [trial["grades"][name] for trial in trials if trial["grades"] is not None]
        passed = sum(results)
        # An unscored attempt prevents any claim about three repeated answers.
        if len(results) < len(trials):
            repeat = "incomplete"
        elif passed == len(trials):
            repeat = "all_passed"
        elif passed == 0:
            repeat = "none_passed"
        else:
            repeat = "mixed"
        measures[name] = dict(passes=passed, graded=len(results), planned=len(trials),
                              repeat=repeat)
    # Preserve the original summary keys for consumers of the first pilot.
    return dict(passes=measures["overall_reliability"]["passes"], planned=len(trials),
                outcomes=[t["outcome"] for t in trials], measures=measures, trials=trials)


def report(folder):
    plan, attempts, fingerprint = prepare(folder)
    key, packet = read(folder / "key.json"), read(folder / "review.json")
    rubric = key.get("rubric", 1)
    if type(rubric) is not int or rubric not in (1, 2, RUBRIC):
        raise ValueError("Unknown review rubric.")
    if ("protocol" in plan) != (rubric == RUBRIC):
        raise ValueError("Review rubric does not match the planned methodology.")
    mapping = key["mapping"]
    expected = [i for i, a in enumerate(attempts) if a["status"] == "answer"]
    if (key["fingerprint"] != fingerprint or set(mapping) != set(packet)
            or sorted(mapping.values()) != expected):
        raise ValueError("Review no longer matches the frozen attempts.")
    facts = validate(read(CASE))
    trials = [dict(attempt=i, outcome=a["status"], grades=None)
              for i, a in enumerate(attempts, 1)]
    for code, i in mapping.items():
        row = packet[code]
        if row["response"] != attempts[i]["response"]:
            raise ValueError("Edited or mismatched response.")
        if any(row[k] is None for k in facts):
            raise ValueError(f"Pending review {code}.")
        if not isinstance(row["notes"], str) or not row["notes"].strip():
            raise ValueError(f"Explain review {code}.")
        grades = grade(row, facts, rubric)
        trials[i]["grades"] = grades
        trials[i]["outcome"] = "pass" if grades["overall_reliability"] else "fail"
    groups = {}
    for p in range(3):
        group = summarize([trial for trial, prompt_index in zip(trials, plan["order"])
                           if prompt_index == p])
        group["protocol"] = plan.get("protocol")
        groups[f"P{p+1}"] = group
    return groups


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    start = commands.add_parser("init")
    start.add_argument("--model", required=True)
    start.add_argument("--settings", required=True)
    start.add_argument("--seed", type=int, default=secrets.randbits(32))
    for parser in (start, commands.add_parser("blind"), commands.add_parser("report")):
        parser.add_argument("run")
    args = cli.parse_args()
    if not args.run.isidentifier():
        cli.error("Use a simple run name such as pilot01.")
    folder = ROOT / "private" / args.run
    try:
        if args.command == "init":
            init(folder, args.model, args.settings, args.seed)
        elif args.command == "blind":
            blind(folder)
        else:
            print(json.dumps(report(folder), indent=2))
            return
        print("Prepared", folder)
    except (OSError, ValueError, KeyError, TypeError) as err:
        cli.error(str(err))


if __name__ == "__main__":
    main()
