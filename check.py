"""Check the development fixture without contacting a model or spending credits."""
import json
from pathlib import Path

def validate(task):
    rows = task["rows"]
    totals = {month: sum(r[month] for r in rows) for month in ("January", "February")}
    drops = {r["region"]: r["January"] - r["February"] for r in rows}
    if totals["February"] >= totals["January"] or list(drops.values()).count(max(drops.values())) != 1:
        raise ValueError("The task requires an overall decline and a unique largest contributor.")
    facts = dict(totals, largest_decline=max(drops, key=drops.get))
    if any(task["expected"][k] != v for k, v in facts.items()):
        raise ValueError("Answer key disagrees with the sales data.")
    if task["expected"]["cause_established"] is not False:
        raise ValueError("This sales table cannot establish a cause.")
    prompts = task["prompts"]
    if len(prompts) != 3 or len({p.strip() for p in prompts if p.strip()}) != 3:
        raise ValueError("Three distinct prompts required.")
    return facts


if __name__ == "__main__":
    task = json.loads((Path(__file__).parent / "benchmarks/sales-001.json").read_text())
    facts = validate(task)
    print(task["id"], facts, "Numeric checks passed. Review causal claims manually.")
