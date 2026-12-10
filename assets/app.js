/* ==========================================================================
   os-2026-alibaba-trace — Bilingual Toggle, Interactive Explorers & Lightbox
   ========================================================================== */

(function () {
  let currentLang = "zh";
  let currentBandMetric = "cpu";
  let currentRegime = "all";

  const BAND_DATA = {
    cpu: {
      legend: {
        zh: ["低 (<25%)", "中 (25–40%)", "高 (>=40%)"],
        en: ["Low (<25%)", "Medium (25–40%)", "High (>=40%)"],
      },
      rows: [
        { label: "0–4h (Peak)", vals: [15.7, 64.4, 19.9] },
        { label: "4–8h (Mid)", vals: [45.3, 54.6, 0.2] },
        { label: "8–12h (Late)", vals: [78.5, 21.5, 0.0] },
      ],
      note: {
        zh: "高 CPU 機器比例從 19.9% 一路歸零（0.0%），低 CPU 機器則從 15.7% 暴增至 78.5%：反映單機 OS 即時分時多工（time-multiplexing），執行緒阻塞或結束後算力立刻釋放。",
        en: "High-CPU machines drop from 19.9% to 0.0%, while Low-CPU machines jump from 15.7% to 78.5%—reflecting instantaneous OS CPU time-multiplexing once runnable threads sleep or exit.",
      },
    },
    mem: {
      legend: {
        zh: ["低 (<40%)", "中 (40–60%)", "高 (>=60%)"],
        en: ["Low (<40%)", "Medium (40–60%)", "High (>=60%)"],
      },
      rows: [
        { label: "0–4h (Peak)", vals: [15.9, 51.1, 33.0] },
        { label: "4–8h (Mid)", vals: [27.0, 62.1, 10.9] },
        { label: "8–12h (Late)", vals: [27.6, 71.1, 1.3] },
      ],
      note: {
        zh: "高記憶體機器雖由 33.0% 降至 1.3%，但中記憶體區間（40–60%）逆勢攀升至 71.1%：顯示記憶體具高度狀態黏著性（heap 釋放惰性、常駐容器與 Linux Page Cache）。",
        en: "High-Memory shrinks from 33.0% to 1.3%, yet Medium-Memory (40–60%) climbs to 71.1%—demonstrating stateful residency from lazy heap release, long-lived containers, and Linux Page Cache.",
      },
    },
  };

  const REGIME_DATA = {
    all: {
      title: { zh: "全叢集全部機器 (n = 1,310)", en: "All Active Machines (n = 1,310)" },
      stats: {
        zh: [
          ["Pearson r", "0.824"],
          ["Spearman rho", "0.653"],
          ["CPU > Mem 機器數", "0 / 1,310"],
          ["核心解讀", "全域高相關主要受到「雙峰兩群」上下拉開所致，並非所有機器內部同步等比例成長。"],
        ],
        en: [
          ["Pearson r", "0.824"],
          ["Spearman rho", "0.653"],
          ["Machines with CPU > Mem", "0 / 1,310"],
          ["Key Takeaway", "The high global correlation is largely driven by the separation between the low and main bimodal clusters."],
        ],
      },
    },
    main: {
      title: { zh: "主群內部 (CPU >= 27%, n = 1,098)", en: "Main Cluster (CPU >= 27%, n = 1,098)" },
      stats: {
        zh: [
          ["Pearson r", "0.422"],
          ["佔全叢集比例", "83.8%"],
          ["高 Mem 中低 CPU", "185 台 (14.1%)"],
          ["核心解讀", "扣除分群效應後相關性驟降至 r = 0.422，同一層級內的 CPU 與記憶體佔用相對獨立。"],
        ],
        en: [
          ["Pearson r", "0.422"],
          ["Cluster Share", "83.8%"],
          ["High-Mem / Low-CPU", "185 machines (14.1%)"],
          ["Key Takeaway", "Removing the inter-cluster gap cuts correlation to r = 0.422, revealing substantial independent variation."],
        ],
      },
    },
    low: {
      title: { zh: "次群內部 (CPU < 27%, n = 212)", en: "Secondary Sub-Cluster (CPU < 27%, n = 212)" },
      stats: {
        zh: [
          ["Pearson r", "0.619"],
          ["佔全叢集比例", "16.2%"],
          ["長期低 CPU (<=20% 佔 >=80% 時間)", "17 台"],
          ["核心解讀", "多位於 ~23% CPU / ~33% 記憶體區帶，包含低負載與特殊容量節點。"],
        ],
        en: [
          ["Pearson r", "0.619"],
          ["Cluster Share", "16.2%"],
          ["Persistently Low CPU (<=20% for >=80%)", "17 machines"],
          ["Key Takeaway", "Concentrated around ~23% CPU and ~33% memory, including lightly loaded and special-tier nodes."],
        ],
      },
    },
    highmem: {
      title: { zh: "高記憶體規格節點 (cap_mem = 1.0, n = 12)", en: "High-Memory Hardware Pool (cap_mem = 1.0, n = 12)" },
      stats: {
        zh: [
          ["尖峰平均 CPU", "9.3%"],
          ["尖峰平均 Memory", "29.0%"],
          ["實體 CPU 核心數", "64 cores"],
          ["核心解讀", "這 12 台高記憶體規格節點在尖峰期間幾乎保持低負載，反映叢集排程器的異質資源池隔離策略。"],
        ],
        en: [
          ["Peak Mean CPU", "9.3%"],
          ["Peak Mean Memory", "29.0%"],
          ["Physical Cores", "64 cores"],
          ["Key Takeaway", "These 12 high-memory nodes stay lightly utilized during peak hours, pointing to isolated scheduler pools/reservations."],
        ],
      },
    },
  };

  function applyLanguage(lang) {
    currentLang = lang;
    document.documentElement.lang = lang === "zh" ? "zh-Hant" : "en";
    document.querySelectorAll("[data-zh][data-en]").forEach((el) => {
      el.innerHTML = el.getAttribute(`data-${lang}`);
    });
    const langBtn = document.getElementById("langToggle");
    if (langBtn) {
      langBtn.textContent = lang === "zh" ? "EN / 繁中" : "繁中 / EN";
    }
    renderBandExplorer();
    renderRegimeExplorer();
  }

  function renderBandExplorer() {
    const data = BAND_DATA[currentBandMetric];
    const barsHost = document.getElementById("bandBars");
    const legendHost = document.getElementById("bandLegend");
    const noteHost = document.getElementById("bandNote");
    if (!barsHost || !legendHost || !noteHost) return;

    barsHost.innerHTML = data.rows
      .map((row) => {
        const [low, mid, high] = row.vals;
        return `
          <div class="band-row">
            <div class="band-win-label">${row.label}</div>
            <div class="band-bar" role="img" aria-label="${row.label}: ${low}%, ${mid}%, ${high}%">
              <div class="band-seg band-low" style="width:${low}%">${low >= 5 ? low.toFixed(1) + "%" : ""}</div>
              <div class="band-seg band-mid" style="width:${mid}%">${mid >= 5 ? mid.toFixed(1) + "%" : ""}</div>
              <div class="band-seg band-high" style="width:${high}%">${high >= 5 ? high.toFixed(1) + "%" : ""}</div>
            </div>
          </div>
        `;
      })
      .join("");

    const labels = data.legend[currentLang];
    const dotColors = ["#6baed6", "#fd8d3c", "#d94801"];
    legendHost.innerHTML = labels
      .map(
        (lbl, idx) =>
          `<span><i class="legend-dot" style="background:${dotColors[idx]}"></i>${lbl}</span>`
      )
      .join("");

    noteHost.textContent = data.note[currentLang];
  }

  function renderRegimeExplorer() {
    const data = REGIME_DATA[currentRegime];
    const host = document.getElementById("regimeDetails");
    if (!host || !data) return;

    const rows = data.stats[currentLang]
      .map(
        ([k, v]) => `<tr><th style="width:36%">${k}</th><td>${v}</td></tr>`
      )
      .join("");

    host.innerHTML = `
      <h4 style="margin:0 0 10px;font-size:1rem;">${data.title[currentLang]}</h4>
      <div class="table-wrap">
        <table><tbody>${rows}</tbody></table>
      </div>
    `;
  }

  function initInteractiveControls() {
    const langBtn = document.getElementById("langToggle");
    if (langBtn) {
      langBtn.addEventListener("click", () => {
        applyLanguage(currentLang === "zh" ? "en" : "zh");
      });
    }

    document.querySelectorAll("[data-band-metric]").forEach((btn) => {
      btn.addEventListener("click", () => {
        currentBandMetric = btn.getAttribute("data-band-metric");
        document.querySelectorAll("[data-band-metric]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        renderBandExplorer();
      });
    });

    document.querySelectorAll("[data-regime]").forEach((btn) => {
      btn.addEventListener("click", () => {
        currentRegime = btn.getAttribute("data-regime");
        document.querySelectorAll("[data-regime]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        renderRegimeExplorer();
      });
    });
  }

  function initLightbox() {
    const modal = document.getElementById("lightbox");
    const modalImg = document.getElementById("lightboxImg");
    const modalCap = document.getElementById("lightboxCaption");
    const closeBtn = document.getElementById("lightboxClose");
    if (!modal || !modalImg || !modalCap || !closeBtn) return;

    document.querySelectorAll(".figure-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const img = btn.querySelector("img");
        if (!img) return;
        modalImg.src = img.getAttribute("src");
        modalImg.alt = img.getAttribute("alt") || "";
        const capEl = btn.parentElement.querySelector(".figure-caption span");
        modalCap.textContent = capEl ? capEl.textContent : img.alt;
        modal.classList.add("open");
      });
    });

    const close = () => modal.classList.remove("open");
    closeBtn.addEventListener("click", close);
    modal.addEventListener("click", (e) => {
      if (e.target === modal) close();
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") close();
    });
  }

  function initCopyButtons() {
    document.querySelectorAll("[data-copy-target]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const targetId = btn.getAttribute("data-copy-target");
        const el = document.getElementById(targetId);
        if (!el) return;
        const text = el.textContent.trim();
        try {
          await navigator.clipboard.writeText(text);
          const old = btn.textContent;
          btn.textContent = currentLang === "zh" ? "已複製" : "Copied";
          setTimeout(() => {
            btn.textContent = old;
          }, 1500);
        } catch (_) {
          // ignore clipboard errors on local file:// restrictions
        }
      });
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    initInteractiveControls();
    initLightbox();
    initCopyButtons();
    applyLanguage("zh");
  });
})();
