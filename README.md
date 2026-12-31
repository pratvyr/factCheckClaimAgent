# Fact Check Claim Agent

Checks a claim against a mock evidence corpus: token overlap, negation flips and number mismatches drive the verdict.

Part of Prat's research/data agent series (batch A4, 2026-12-30). Mock LLM/corpus
by default: everything runs offline with the Python standard library only.
Outward actions (alerts, publishing) are approval-gated where present, and
every run emits an `audit` trail in its output.

## Run

```bash
python3 main.py --demo
python3 -m unittest discover -s tests -v
```

## Sample output (real run, 2026-12-30)

```
[
  {
    "claim": "ESP32 deep sleep current is about 10 microamps",
    "verdict": "supported",
    "overlap": 1.0,
    "evidence": "ESP32 deep sleep current is about 10 microamps",
    "negation_flip": false,
    "number_mismatch": false,
    "audit": [
      "mock corpus only",
      "verdict is heuristic, human review advised"
    ]
  },
  {
    "claim": "ESP32 deep sleep current is about 500 microamps",
    "verdict": "contradicted",
    "overlap": 0.857,
    "evidence": "ESP32 deep sleep current is about 10 microamps",
    "negation_flip": false,
    "number_mismatch": true,
    "audit": [
      "mock corpus only",
      "verdict is heuristic, human review advised"
    ]
  },
  {
    "claim": "The moon landing was filmed in a studio",
    "verdict": "insufficient_evidence",
    "overlap": 0.0,
    "evidence": "ESP32 deep sleep current is about 10 microamps",
    "negation_flip": false,
    "number_mismatch": false,
    "audit": [
      "mock corpus only",
      "verdict is heuristic, human review advised"
    ]
  }
]
```

## Files

- `fact_check_claim_agent.py` — core logic
- `main.py` — CLI
- `sample_evidence.txt` — sample input
- `tests/test_fact_check_claim_agent.py` — unit tests (7 passing)
- `REPORT.md` — build report
