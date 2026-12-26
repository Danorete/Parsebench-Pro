from tempfile import TemporaryDirectory
from inspect_ai import eval
from inspect_ai.model import ModelOutput, get_model
from sales_contrasts import sales_contrasts, suite, summarize

data = suite()
assert set(i for pair in data["pairs"] for i in pair[:2]) == set(range(10))
assert all(t in data["labels"] for _, _, t in data["items"])
assert len(set(key for key, _, _ in data["items"])) == 10
model = get_model("mockllm/model", custom_outputs=[
    ModelOutput.from_content("mockllm/model", "possible") for _ in range(30)
])
with TemporaryDirectory() as folder:
    log, = eval(sales_contrasts(), model=model, log_dir=folder, display="none")
    result = summarize(log)
    assert result["draft_matches"] == 9 and result["stable_items"] == 10
    assert result["invalid"] == 0
    print("30 mock answers, 9 draft matches, 10 stable statements")
