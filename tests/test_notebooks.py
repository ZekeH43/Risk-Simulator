"""Keep the single-ticker notebook pointed at data that exists."""

import ast
import json

from risk_reward.data import ROOT, available_tickers

NOTEBOOK = ROOT / "Single_Ticker_Scenarios.ipynb"


def _ticker_assignments(path):
    assignments = []
    for cell in json.loads(path.read_text(encoding="utf-8"))["cells"]:
        if cell["cell_type"] == "code":
            for node in ast.walk(ast.parse("".join(cell["source"]))):
                if isinstance(node, ast.Assign) and any(
                    isinstance(target, ast.Name) and target.id == "TICKER"
                    for target in node.targets
                ):
                    assignments.append(ast.literal_eval(node.value))
    return assignments


def test_single_ticker_notebook_sets_one_available_ticker():
    assignments = _ticker_assignments(NOTEBOOK)
    assert len(assignments) == 1
    assert assignments[0] in available_tickers()


def test_no_per_ticker_notebook_copies_remain():
    notebooks = {path.name for path in ROOT.glob("*.ipynb")}
    assert notebooks == {
        "Risk_Simulator.ipynb",
        "Simulation_Concepts.ipynb",
        "Single_Ticker_Scenarios.ipynb",
    }
