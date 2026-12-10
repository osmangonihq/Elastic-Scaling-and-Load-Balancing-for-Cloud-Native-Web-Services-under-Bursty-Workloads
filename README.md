# Elastic Scaling and Load Balancing for Cloud-Native Web Services under Bursty Workloads

Paper: *Elastic Scaling and Load Balancing for Cloud-Native Web Services under Bursty Workloads: A Simulation-Based Evaluation*
Submitted to the *Journal of Simulation* (Taylor & Francis).

## What is in this repository

| File | Contents |
| --- | --- |
| `paper.pdf` | The paper, 12 pages |
| `paper_jos.pdf` | Submission version: single column, double-spaced, line-numbered |
| `cover_letter.txt` | Letter sent with the submission |
| `figures/` | All 21 figures at 300 dpi |

## Code and data

The simulator, the raw results, the trace data and the validation runs are kept in a separate
repository so that this one stays focused on the paper:

**https://github.com/osmangonihq/elastic-scaling-load-balancing-simulation**

That repository contains everything needed to regenerate every number and figure in the paper:
the fixed-step simulator, the container and queue validation scripts, the measured Wikimedia
traces, and the result files. All random seeds are fixed.

## Summary of results

- Predictive scaling: 0.96 s mean response time, 22.0% SLA violations, USD 0.126 per 10 min
- Static tier of four replicas: 39.14 s, 82.3%, USD 0.100
- Kubernetes HPA (proportional rule): 2.74 s, 32.8%, USD 0.124
- Least connections: P95 0.396 s against 0.665 s for random
- Tuned headroom (rho* = 0.40): 2.8% violations at USD 0.185, beating eight static replicas on both axes
- Adaptive headroom: 6.5% violations at USD 0.163, within one point of the best fixed setting on four workloads
- Validation: 6.1% mean error against a measured four-server queue, 5.8% against four HTTP containers

Osman Goni, School of Computer Science & Technology, Nanjing University of Information Science & Technology.
ORCID: 0009-0003-2400-6802.
