# Project Proposal & Analysis Plan

> **Course Project:** Operating Systems Final Project — **Topic 2: CPU and Memory Resource Analysis in Real Computing Systems**  
> **Dataset:** Alibaba Cluster Trace 2017 (`cluster-trace-v2017`), sourced from [alibaba/clusterdata](https://github.com/alibaba/clusterdata)

---

## 1. Motivation & Goals

Resource usage in production datacenters is shaped jointly by **single-machine operating system (OS) mechanisms** and **cluster-scheduler placement policies**. Simplified textbook models often assume CPU and memory rise and fall together, or treat high utilization as synonymous with system overload and degraded user-perceived performance.

Using production telemetry from **Alibaba Cluster Trace 2017**, this project pursues three main objectives:
1. **Quantify peak CPU and memory behavior across machines:** Measure load variability, high-load persistence, inter-machine inequality, and asymmetric resource mismatch.
2. **Separate single-machine OS behavior from cluster-scheduler decisions:** Connect empirical patterns to OS CPU time-multiplexing, runqueue load (`load1` vs. physical core count), memory residency / Linux Page Cache, and scheduler reservations.
3. **Evaluate whether high utilization implies degraded performance:** Compare 5-minute `util_cpu` against 1-minute `load1` and physical core saturation (`cap_cpu`) to test when queuing actually occurs.

---

## 2. Dataset & Preprocessing Plan

### 2.1 Files and Schema
- **`server_usage.csv`** (headerless): `timestamp` (s), `machine_id`, `util_cpu` (%), `util_mem` (%), `util_disk` (%), `load1`, `load5`, `load15`.
- **`server_event.csv`**: Used to cross-check total machine inventory, static hardware capacities (`cap_cpu`, `cap_mem`, `cap_disk`), and error/lifecycle events (`event_type`, `event_detail`).

### 2.2 Data-Quality Verification Plan
- Verify sampling coverage and interval regularity (expected `300` s intervals).
- Check value bounds (`0–100%`), missing fields, and duplicate `(machine_id, timestamp)` pairs.
- Inspect per-machine record counts to determine whether missing samples reflect synchronized telemetry dropouts or machine failures.
- Confirm per-machine physical CPU core count (`cap_cpu`) as the reference threshold for `load1` saturation.

### 2.3 Peak Access Window Definition
- Compute cluster-wide mean CPU utilization at every 5-minute timestamp.
- Apply a **4-hour sliding window** (`48` consecutive samples) to identify the contiguous segment with maximum mean CPU utilization, and compare it against subsequent windows (`4–8 h` and `8–12 h`).

---

## 3. Research Questions & Metrics

| Research Question | Core Focus | Planned Metrics & Charts |
|---|---|---|
| **RQ1: Peak Variability, Persistence & Inequality** | Is high peak load persistent across hours or short-lived and bursty? How unequal is utilization across machines? | Per-machine std. dev., Gini coefficient, `P90/P10` ratio, fraction of peak window spent above/below thresholds (`CPU >= 50%/60%`, `CPU <= 20%`, `Mem >= 60%/70%`), scatter & persistence histograms |
| **RQ2: CPU–Memory Correlation, Mismatch & Runqueue** | Do CPU and memory scale together? Which direction does mismatch favor? When does `load1` exceed physical cores? | Global vs. intra-cluster Pearson `r` / Spearman `rho`, `(Mem - CPU)` gap analysis, `cap_mem` tier breakdown, `load1 > cap_cpu` incidence & conditional CPU/disk averages |
| **RQ3: Post-Peak Utilization Band Shifts** | How do machine proportions across Low/Medium/High bands shift after the peak window, and how do CPU vs. memory release rates differ? | Thresholds grounded in the bimodal split (`CPU`: `<25% / 25–40% / >=40%`; `Mem`: `<40% / 40–60% / >=60%`) across `0–4 h`, `4–8 h`, and `8–12 h` stacked bar charts |

---

## 4. Four-Week Execution Plan

| Week | Planned Activities | Deliverables |
|---|---|---|
| **Week 1** | Data acquisition, quality checks, peak-window selection, proposal & analysis plan | `week1_quality_check.py`, `explore_week1.ipynb`, `PROPOSAL.md` / `PROPOSAL_zh.md`, Week 1 figures |
| **Week 2** | Peak-window (`0–4 h`) CPU and memory distributions and bimodal discovery | `explore_week2.ipynb`, `week2_peak_resource_dist.png` |
| **Week 3** | RQ1–RQ3 experiments, OS-level interpretation, and limitations | `explore_week3.ipynb`, `week3_rq1~rq3` figures, updated bilingual READMEs |
| **Week 4** | End-to-end reproducibility test, static project website, presentation & speaker notes | `reproduce_all.py`, `index.html`, `slides.html`, `OS_Final_Project_Topic2_Presentation.pptx`, `PRESENTATION.md` |
