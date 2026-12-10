# Elastic Scaling and Load Balancing: IEEE Paper

IEEE-formatted paper: *Elastic Scaling and Load Balancing for Cloud-Native Web Services under Bursty Workloads: A Simulation-Based Evaluation*.

This repository contains the compiled paper, the simulation code that produced every result, the raw data and the figures. The paper uses nine experiment groups to study static, reactive and predictive scaling together with three load balancers, including a headroom-target sweep, a forecast ablation and a two-dimensional sensitivity surface.

## Contents

| Path | Description |
| --- | --- |
| `paper.pdf` | Compiled IEEEtran paper |
| `final_report_simulation.py` | Discrete-event simulator (E1-E9); writes all CSV files and analysis figures |
| `make_top_tier_figures.py` | Generates the architecture, burst anatomy, CDF, Pareto, heatmap and comparison figures |
| `make_architecture_figure.py` | Standalone architecture diagram generator |
| `final_report_results.csv` | Raw results, 215 configuration/seed runs |
| `final_report_summary.txt` | Mean and standard deviation per configuration |
| `final_report_timeseries.csv` | Per-window time series for the representative runs |
| `figures/` | All figures used in the paper |

## Running the experiment

```bash
pip install numpy matplotlib
python3 final_report_simulation.py
python3 make_top_tier_figures.py
```

Seeds are fixed (11, 22, 33, 44, 55), so re-running reproduces the same CSV files and figures.

Osman Goni, School of Computer Science & Technology, Nanjing University of Information Science & Technology, Nanjing, China.
