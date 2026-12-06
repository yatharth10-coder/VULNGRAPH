# VULNGRAPH — Cyber Risk Research Lab
Graph-based defensive remediation prioritization under constrained patch budgets.

## Research question
How do topology-aware and exposure-based remediation policies compare in reducing simulated critical-asset impact?

## Run
```bash
pip install -r requirements.txt
python engine.py
python -m streamlit run app.py
```
The benchmark CSV is included; training or downloading data is not required. The dashboard also computes selected scenarios interactively.

## Design
24 synthetic assets in four zones; directed acyclic exposure graphs; five topology seeds, two connectivity settings, three benchmark budgets, five remediation policies. Risk is expected summed critical-asset impact across 1,500 Monte Carlo trials. Greedy risk selection uses separate 400-trial draws. Common random numbers enable paired policy comparisons. Patch effectiveness is assumed to be 90% reduction in activation probability.

## Outputs
Interactive network graph, per-asset reach probability, residual risk, policy comparison, downloadable CSV, and multi-scenario benchmark with descriptive variability.

## Limitations
Synthetic assumptions, not calibrated exploit probabilities or real network data. No live scanning, exploitation, CVE lookup or production security guarantee. Equal patch costs and independent transitions are simplifications. Greedy is not globally optimal. Monte Carlo standard error measures simulation sampling noise only.

## Files
- `engine.py`: simulation and benchmark
- `app.py`: Streamlit dashboard
- `results/benchmark.csv`: generated benchmark
- `test_engine.py`: basic invariant tests
