# 專題提案與分析計畫（Proposal & Analysis Plan）

> **課程專題：** 作業系統期末專題 — **Topic 2: CPU and Memory Resource Analysis in Real Computing Systems**  
> **資料來源：** Alibaba Cluster Trace 2017（`cluster-trace-v2017`），取自 [alibaba/clusterdata](https://github.com/alibaba/clusterdata)

---

## 1. 研究動機與專題目標

真實資料中心的資源使用行為同時受到**單機作業系統（OS）核心機制**與**叢集排程器（Cluster Scheduler）配置策略**的雙重影響。許多教科書或實驗室模擬往往假設 CPU 與記憶體負載同步波動，或將「高使用率」直接等同於「系統過載／使用者體驗惡化」。

本專題透過分析真實大規模生產環境的 **Alibaba Cluster Trace 2017**，達成以下三個核心目標：
1. **量化真實叢集尖峰時段的 CPU 與記憶體行為**：包含負載波動幅度、高負載持續性、機器間不平衡度，以及兩類資源之間的錯配情形。
2. **釐清單機 OS 行為與叢集排程決策的界線**：從排程分時多工、Runqueue（`load1` vs. 實體核心數）、Page Cache 與記憶體配置黏著性出發，區分哪些現象源自單機 OS 核心、哪些來自叢集排程與資源預留。
3. **檢驗高使用率與效能惡化的關係**：透過 `util_cpu` 與 `load1` 及實體核心門檻的對照，驗證「沒有排隊飽和時，高使用率不等於效能惡化」。

---

## 2. 資料集與前處理規劃

### 2.1 使用檔案與欄位
- **`server_usage.csv`**：無表頭，含 `timestamp`（秒）、`machine_id`、`util_cpu`（%）、`util_mem`（%）、`util_disk`（%）、`load1`、`load5`、`load15`。
- **`server_event.csv`**：用於核對總機器數量、硬體規格（`cap_cpu`、`cap_mem`、`cap_disk`）與機器異常事件（`event_type` / `event_detail`）。

### 2.2 資料品質檢查項目
- 驗證時間覆蓋範圍與取樣間隔（預期每 `300` 秒一筆）
- 檢查數值合法範圍（`0–100%`）、空值列與 `(machine_id, timestamp)` 重複紀錄
- 統計每台機器紀錄筆數，追查缺漏時間點與僅出現在 `server_event.csv` 的機器原因
- 確認實體 CPU 核心數（`cap_cpu`），建立評估 `load1` 是否飽和的基準線

### 2.3 尖峰視窗（Peak Access Window）定義
- 計算每個時間點全叢集機器的平均 CPU 使用率
- 使用 **4 小時滑動視窗**（`48` 個連續取樣點）尋找平均 CPU 使用率最高的區段作為尖峰期，並與非尖峰時段（`4–8h`、`8–12h`）進行跨時段比較

---

## 3. 研究問題（Research Questions）與分析指標

| 研究問題 | 核心關注點 | 規劃使用指標與視覺化 |
|---|---|---|
| **RQ1：尖峰期波動、持續性與不平衡度** | 尖峰時段各機器的高負載究竟是「長期佔用」還是「短暫突發」？機器之間的不平衡程度有多高？ | 各機器標準差、Gini 係數、`P90/P10` 比值、高/低負載時間比例門檻（`CPU >= 50%/60%`、`CPU <= 20%`、`Mem >= 60%/70%`）、散點圖與持續比例直方圖 |
| **RQ2：CPU 與記憶體相關性、資源錯配與 Runqueue** | CPU 與記憶體使用率是否同步成長？資源錯配偏向哪一側？`util_cpu` 與 `load1` 在何時反映核心排隊壓力？ | 全叢集與次分群內部 Pearson `r` / Spearman `rho`、`(Mem - CPU)` 差距統計、`cap_mem` 高規格節點對照、`load1 > cap_cpu` 比例與平均 CPU/Disk 檢驗 |
| **RQ3：尖峰後使用率區間轉移** | 離開尖峰時段後，CPU 與記憶體的低／中／高區間分布如何演變？兩者的釋放速度有何差異？ | 依雙峰分布界線制定 CPU（`<25% / 25–40% / >=40%`）與記憶體（`<40% / 40–60% / >=60%`）區間，比較 `0–4h`、`4–8h`、`8–12h` 堆疊比例轉移 |

---

## 4. 四週執行時程規劃

| 週次 | 工作項目 | 主要產出 |
|---|---|---|
| **Week 1** | 資料取得、品質檢查、尖峰視窗選擇、撰寫提案與分析計畫 | `week1_quality_check.py`、`explore_week1.ipynb`、`PROPOSAL_zh.md` / `PROPOSAL.md`、Week 1 圖表 |
| **Week 2** | 尖峰時段（0–4h）CPU 與記憶體分布探索、雙峰現象觀察 | `explore_week2.ipynb`、`week2_peak_resource_dist.png` |
| **Week 3** | 執行 RQ1–RQ3 實驗分析、完成 OS 層面解讀與研究限制說明 | `explore_week3.ipynb`、`week3_rq1~rq3` 圖表、更新雙語 README |
| **Week 4** | 全流程重現性測試、建立靜態專題網站與簡報（含講稿） | `reproduce_all.py`、`index.html`、`slides.html`、`OS_Final_Project_Topic2_Presentation.pptx`、`PRESENTATION.md` |
