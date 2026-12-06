
# VULNGRAPH — Cyber Risk Research Lab

### Graph-Based Cyber Risk Modeling and Budget-Constrained Vulnerability Remediation Using Monte Carlo Simulation

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Cybersecurity](https://img.shields.io/badge/Cybersecurity-Research-00599C?style=for-the-badge)
![Graph Theory](https://img.shields.io/badge/Graph_Theory-Network_Analysis-purple?style=for-the-badge)
![Monte Carlo](https://img.shields.io/badge/Monte_Carlo-Simulation-orange?style=for-the-badge)
![Tests](https://img.shields.io/badge/Unit_Tests-3_Passed-success?style=for-the-badge)

---

## Live Interactive Research Dashboard

**Explore the deployed research application:**

https://vulngraph.streamlit.app/

The interactive dashboard enables users to investigate synthetic network exposure, compare vulnerability remediation strategies, visualize risk propagation, and evaluate defensive decisions under limited patching budgets.

---

## Abstract

Modern enterprise networks consist of interconnected digital assets whose security risks cannot always be evaluated independently. Conventional vulnerability prioritization approaches may overlook the structural relationships between assets and the potential propagation of exposure across interconnected systems.

VULNGRAPH is a research-oriented cybersecurity framework that investigates graph-based cyber risk modeling and budget-constrained vulnerability remediation through stochastic Monte Carlo simulation.

The framework represents synthetic network infrastructure as directed acyclic graphs and evaluates five defensive remediation strategies using probabilistic exposure propagation and critical-asset impact estimation.

The experimental methodology incorporates multiple network topologies, connectivity densities, remediation budgets, independent policy-selection samples, and repeated simulation trials.

The objective is to investigate how network-aware defensive prioritization can reduce simulated critical-asset exposure under constrained remediation resources.

---

## Research Question

> How can graph-based vulnerability prioritization and stochastic risk modeling improve defensive remediation decisions when organizations have limited security resources?

---

## Research Objectives

- Model interconnected network assets using graph-based representations.
- Investigate probabilistic exposure propagation across synthetic network infrastructure.
- Estimate expected critical-asset impact using Monte Carlo simulation.
- Compare conventional and risk-aware remediation strategies.
- Investigate the relationship between network connectivity and cyber risk.
- Evaluate defensive decisions under constrained patching budgets.
- Analyze performance variability across multiple experimental configurations.
- Provide an interactive environment for reproducible cybersecurity experimentation.

---

## Research Domains

- Cybersecurity
- Cyber Risk Modeling
- Vulnerability Management
- Graph Theory
- Network Security
- Stochastic Simulation
- Monte Carlo Methods
- Defensive Security Engineering
- Security Resource Optimization
- Computational Risk Analysis

---

## System Architecture

```mermaid
flowchart TD
    A[Synthetic Network Generation] --> B[Graph Construction]
    B --> C[Asset Exposure and Impact Modeling]
    C --> D[Probabilistic Exposure Propagation]
    D --> E[Monte Carlo Risk Estimation]
    E --> F[Remediation Strategy Evaluation]
    F --> G[Budget-Constrained Asset Selection]
    G --> H[Residual Risk Estimation]
    H --> I[Multi-Scenario Benchmarking]
    I --> J[Interactive Research Dashboard]
```

---

## Experimental Configuration

| Parameter | Configuration |
|---|---|
| Network assets | 24 |
| Network zones | 4 |
| Exposure links | 31 in the displayed reference scenario |
| Graph structure | Directed acyclic graph |
| Network topology seeds | 5 |
| Connectivity densities | 2 |
| Remediation budgets | 1, 3 and 5 assets |
| Benchmark configurations | 30 |
| Remediation strategies | 5 |
| Evaluation trials per policy | 1,500 |
| Greedy selection trials | 400 |
| Assumed remediation effectiveness | 90% reduction in asset activation probability |
| Evaluation approach | Offline stochastic simulation |

---

## Graph-Based Network Modeling

The framework represents synthetic network infrastructure as a directed graph:

G = (V, E)

Where:

- V represents network assets.
- E represents directed exposure relationships.
- Each asset has an associated exposure parameter and impact value.
- Critical assets represent high-priority defensive objectives.

The network is organized into four synthetic security zones.

Probabilistic exposure transitions allow the framework to investigate how interconnected assets influence expected critical-asset impact.

The network model is synthetic and does not represent a real organization's infrastructure.

---

## Monte Carlo Risk Estimation

Monte Carlo simulation is used to estimate expected critical-asset impact across repeated stochastic experiments.

For each remediation policy:

1. Generate probabilistic exposure realizations.
2. Evaluate exposure propagation through the synthetic graph.
3. Calculate the resulting critical-asset impact.
4. Repeat the evaluation across 1,500 trials.
5. Estimate mean residual risk and Monte Carlo standard error.

The expected impact estimator can be expressed as:

$$
\hat{R}=\frac{1}{N}\sum_{i=1}^{N}L_i
$$

Where:

- N is the number of simulation trials.
- L_i is the simulated critical-asset impact in trial i.
- R is the estimated expected impact.

Shared random draws are used when evaluating policies to improve the comparability of experimental results.

---

## Vulnerability Remediation Strategies

### 1. Random Remediation

Selects assets randomly within the available remediation budget.

Serves as a comparative baseline for evaluating more structured defensive strategies.

### 2. Exposure-Based Remediation

Prioritizes assets according to their assigned exposure values.

Investigates whether highly exposed assets should receive defensive attention first.

### 3. Graph Centrality-Based Remediation

Uses graph structural importance to prioritize assets.

Investigates whether strategically positioned network assets influence overall exposure propagation.

### 4. Exposure × Impact Remediation

Combines asset exposure and impact values to prioritize remediation.

Represents a risk-scoring approach that considers both exposure and potential consequences.

### 5. Greedy Risk-Based Remediation

Iteratively selects assets according to estimated marginal risk reduction.

Uses a separate 400-trial simulation sample for policy selection.

The selected policy is subsequently evaluated using the larger evaluation sample.

Greedy selection is a heuristic and is not guaranteed to produce a globally optimal solution.

---

## Experimental Results

### Reference Scenario

- Scenario seed: 42
- Network connectivity: 0.08
- Network assets: 24
- Exposure links: 31
- Remediation budget: 3 assets
- Displayed baseline expected impact: approximately 0.129

| Remediation Strategy | Residual Expected Impact | Monte Carlo SE | Reported Impact Reduction |
|---|---:|---:|---:|
| Random | 0.1285 | 0.0365 | 0.00% |
| Exposure | 0.0097 | 0.0068 | 92.48% |
| Centrality | 0.0206 | 0.0129 | 83.94% |
| Exposure × Impact | 0.0193 | 0.0097 | 84.96% |
| Greedy Risk | 0.0097 | 0.0068 | 92.48% |

### Key Observations

- Exposure-based and greedy risk-based remediation achieved the lowest displayed residual expected impact in the reference scenario.
- Both strategies achieved a reported expected impact reduction of approximately 92.48%.
- Centrality-based remediation demonstrated the potential value of incorporating network structure into defensive prioritization.
- Exposure × impact prioritization also substantially reduced simulated expected impact.
- Multi-scenario experiments demonstrate that remediation performance varies with network topology and available patching resources.
- No single reference scenario establishes universal superiority of a remediation strategy.

These findings represent synthetic simulation outcomes and should not be interpreted as validated real-world cybersecurity effectiveness.

---

## Multi-Scenario Benchmarking

The experimental benchmark evaluates remediation strategies across:

- Five network topology seeds.
- Two connectivity densities.
- Three remediation budgets.
- Five defensive prioritization strategies.

This produces 30 experimental configurations and 150 policy-configuration combinations.

The benchmark investigates:

- Sensitivity to network topology.
- Sensitivity to network connectivity.
- Performance under different remediation budgets.
- Average expected impact reduction.
- Between-scenario performance variability.
- Comparative effectiveness of defensive prioritization strategies.

Error bars represent Monte Carlo standard errors or descriptive between-scenario standard deviations, depending on the visualization.

They do not represent validated real-world risk uncertainty.

---

## Interactive Research Dashboard

The deployed Streamlit application provides five research modules:

| Module | Functionality |
|---|---|
| Risk Overview | Comparative residual risk analysis and asset-level statistics |
| Network Graph | Interactive visualization of synthetic network exposure relationships |
| Remediation | Policy comparison, selected assets and expected impact reduction |
| Multi-Scenario Benchmark | Comparative performance across experimental configurations |
| Methodology | Experimental assumptions, evaluation procedures and limitations |

Users can interactively modify:

- Scenario seed
- Network connectivity
- Remediation budget
- Highlighted remediation strategy

---

## Research Dashboard Screenshots

The following screenshots demonstrate the experimental capabilities, interactive visualizations, and defensive risk analysis functionality of VULNGRAPH.

### 1. Executive Research Overview

Research dashboard displaying network statistics, experimental controls, baseline expected impact, and comparative risk analysis.

![Executive Research Overview](screenshot/Screenshot%202026-12-06%20172202.png)

---

### 2. Comparative Risk Analysis

Residual expected impact across remediation strategies, together with asset-level exposure, impact, and reach probability statistics.

![Comparative Risk Analysis](screenshot/Screenshot%202026-12-06%20172227.png)

---

### 3. Interactive Network Exposure Graph

Graph-based visualization of synthetic network infrastructure, critical assets, exposure relationships, and selected remediation targets.

![Network Exposure Graph](screenshot/Screenshot%202026-12-06%20172250.png)

---

### 4. Vulnerability Remediation and Risk Reduction

Comparative evaluation of five defensive remediation policies, selected assets, residual risk, Monte Carlo standard errors, and expected impact reduction.

![Vulnerability Remediation](screenshot/Screenshot%202026-12-06%20172327.png)

---

### 5. Multi-Scenario Experimental Benchmark

Performance comparison across multiple network configurations and remediation budgets, including between-scenario variability.

![Multi-Scenario Benchmark](screenshot/Screenshot%202026-12-06%20172356.png)

---

### 6. Research Methodology and Limitations

Documentation of the stochastic graph model, simulation methodology, experimental assumptions, and research limitations.

![Research Methodology](screenshot/Screenshot%202026-12-06%20172416.png)

---

## Software Testing and Validation

The project includes automated unit tests covering core computational components.

| Test | Status |
|---|---|
| Budget constraint test | PASSED |
| Graph structure test | PASSED |
| Risk calculation test | PASSED |

### Local Test Results

```text
test_engine.py::Tests::test_budget PASSED
test_engine.py::Tests::test_graph PASSED
test_engine.py::Tests::test_risk PASSED

3 passed in 2.72s
```

All three included unit tests passed during local execution.

These tests validate selected computational properties of the framework and do not constitute a comprehensive security audit or formal verification.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core computational implementation |
| Graph Theory | Network exposure representation |
| Monte Carlo Simulation | Stochastic risk estimation |
| Streamlit | Interactive research application |
| Plotly | Interactive experimental visualization |
| Pytest | Automated software testing |
| GitHub | Source code and research documentation |
| Streamlit Community Cloud | Public application deployment |

---

## Repository Structure

```text
VULNGRAPH/
│
├── app.py
├── engine.py
├── test_engine.py
├── requirements.txt
├── README.md
│
├── results/
│
└── screenshot/
    ├── Screenshot 2026-12-06 172202.png
    ├── Screenshot 2026-12-06 172227.png
    ├── Screenshot 2026-12-06 172250.png
    ├── Screenshot 2026-12-06 172327.png
    ├── Screenshot 2026-12-06 172356.png
    └── Screenshot 2026-12-06 172416.png
```

### Core Components

- `app.py` — Interactive research dashboard and visualization interface.
- `engine.py` — Graph modeling, risk simulation, and remediation evaluation engine.
- `test_engine.py` — Automated computational unit tests.
- `requirements.txt` — Required Python dependencies.
- `results/` — Experimental benchmark outputs.
- `screenshot/` — Research dashboard documentation.

---

## Installation and Local Execution

### 1. Clone the repository

```bash
git clone https://github.com/yatharth10-coder/VULNGRAPH.git
```

### 2. Navigate to the project directory

```bash
cd VULNGRAPH
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Launch the research dashboard

```bash
python -m streamlit run app.py
```

The application can be accessed locally at:

http://localhost:8501

### 5. Run automated tests

```bash
python -m pip install pytest
python -m pytest test_engine.py -v
```

---

## Research Reproducibility

The framework supports reproducible experimentation through:

- Explicit scenario seeds.
- Defined network connectivity configurations.
- Documented remediation budgets.
- Repeated Monte Carlo evaluation.
- Shared random draws for policy comparison.
- Separate greedy policy-selection samples.
- Stored experimental benchmark outputs.
- Automated computational unit tests.
- Publicly accessible source code.

Reproducibility remains dependent on the software environment, dependency versions, and experimental configuration.

---

## Research Limitations

- Network infrastructure is synthetically generated.
- The framework does not perform live network scanning.
- Real-world CVE vulnerability feeds are not integrated.
- Exposure probabilities are not empirically calibrated.
- Remediation costs are assumed to be equal.
- Exposure transitions are modeled using simplifying independence assumptions.
- Remediation effectiveness is fixed at an assumed 90%.
- Directed acyclic graphs simplify real-world network relationships.
- Financial losses and operational consequences are not validated.
- Greedy remediation is not guaranteed to be globally optimal.
- Experimental results do not establish production-level security effectiveness.

---

## Future Research Directions

Potential extensions include:

- Integration of public CVE vulnerability intelligence.
- CVSS and EPSS-informed vulnerability prioritization.
- CISA Known Exploited Vulnerabilities catalog integration.
- Realistic enterprise network topology modeling.
- Heterogeneous remediation costs.
- Multi-objective defensive optimization.
- Integer programming-based remediation selection.
- Bayesian cyber risk estimation.
- Dynamic and temporal exposure graphs.
- Graph neural network-based risk prediction.
- Sensitivity analysis of mitigation effectiveness.
- Validation using authorized network telemetry.
- Comparative evaluation against additional optimization algorithms.

These extensions represent future research opportunities rather than currently implemented functionality.

---

## Academic and Research Applications

VULNGRAPH is intended as an educational and experimental research prototype for:

- Undergraduate cybersecurity research.
- Network security experimentation.
- Vulnerability prioritization studies.
- Computational cyber risk analysis.
- Graph-based security modeling.
- Defensive resource allocation research.
- Stochastic optimization experiments.

---

## Methodological References

1. NIST SP 800-30 Rev. 1 — Guide for Conducting Risk Assessments.

   https://csrc.nist.gov/pubs/sp/800/30/r1/final

2. NIST SP 800-40 Rev. 4 — Guide to Enterprise Patch Management Planning.

   https://csrc.nist.gov/pubs/sp/800/40/r4/final

3. FIRST — Common Vulnerability Scoring System.

   https://www.first.org/cvss/

4. FIRST — Exploit Prediction Scoring System.

   https://www.first.org/epss/

These resources provide broader methodological context and potential directions for future research. Their inclusion does not imply that their scoring systems are implemented in the current prototype.

---

## Ethical Use and Research Disclaimer

VULNGRAPH is designed exclusively for educational research, defensive cybersecurity experimentation, and computational risk analysis.

The framework operates on synthetic network graphs and does not perform unauthorized scanning, exploitation, or interaction with external systems.

This project is an AI-assisted undergraduate research prototype, not a peer-reviewed research publication, certified vulnerability scanner, or production-ready enterprise security solution.

---

## Author

**Yatharth Ganeshe**

Bachelor of Computer Applications (BCA)

Amity University Mumbai, India

Research Interests:

Cybersecurity | Artificial Intelligence Security | Network Security | Computational Risk Modeling | Graph-Based Security Analysis

**GitHub Profile:**  
https://github.com/yatharth10-coder

---

## Project Links

**Source Code:**  
https://github.com/yatharth10-coder/VULNGRAPH

**Live Research Dashboard:**  
https://vulngraph.streamlit.app/

---

### VULNGRAPH — Investigating Cyber Risk Through Graph Theory, Stochastic Simulation, and Defensive Optimization.

December 2026
