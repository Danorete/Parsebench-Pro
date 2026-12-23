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
    plan = dict(model=model, settings=settings, seed=seed, order=order,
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
    _, attempts, fingerprint = prepare(folder)
    indices = [i for i, a in enumerate(attempts) if a["status"] == "answer"]
    secrets.SystemRandom().shuffle(indices)
    packet, mapping = {}, {}
    for i in indices:
        code = secrets.token_hex(8)
        mapping[code] = i
        packet[code] = dict(response=attempts[i]["response"], January=None, February=None,
                            largest_decline=None, evidence_limit=None, notes="")
    save(folder / "key.json", dict(mapping=mapping, fingerprint=fingerprint))
    save(folder / "review.json", packet)


def report(folder):
    plan, attempts, fingerprint = prepare(folder)
    key, packet = read(folder / "key.json"), read(folder / "review.json")
    mapping = key["mapping"]
    expected = [i for i, a in enumerate(attempts) if a["status"] == "answer"]
    if (key["fingerprint"] != fingerprint or set(mapping) != set(packet)
            or sorted(mapping.values()) != expected):
        raise ValueError("Review no longer matches the frozen attempts.")
    facts = validate(read(CASE))
    outcomes = [a["status"] for a in attempts]
    for code, i in mapping.items():
        row = packet[code]
        if row["response"] != attempts[i]["response"]:
            raise ValueError("Edited or mismatched response.")
        if any(row[k] is None for k in facts) or type(row["evidence_limit"]) is not bool:
            raise ValueError(f"Pending review {code}.")
        if not isinstance(row["notes"], str) or not row["notes"].strip():
            raise ValueError(f"Explain review {code}.")
        correct = all(row[k] == v for k, v in facts.items())
        outcomes[i] = "pass" if correct and row["evidence_limit"] else "fail"
    summary = {}
    for p in range(3):
        group = [v for v, prompt in zip(outcomes, plan["order"]) if prompt == p]
        summary[f"P{p+1}"] = dict(passes=group.count("pass"), planned=len(group), outcomes=group)
    return summary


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
