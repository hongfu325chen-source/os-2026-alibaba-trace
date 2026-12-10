"""End-to-end reproducibility test runner for os-2026-alibaba-trace.

Runs `week1_quality_check.py` and executes `explore_week1.ipynb`,
`explore_week2.ipynb`, and `explore_week3.ipynb` non-interactively,
verifying all expected PNG charts and core summary metrics.
"""

from __future__ import annotations

import asyncio
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

ROOT = Path(__file__).resolve().parent

REQUIRED_DATA = [
    ROOT / "data" / "server_usage.csv",
    ROOT / "data" / "server_event.csv",
]

NOTEBOOKS = [
    "explore_week1.ipynb",
    "explore_week2.ipynb",
    "explore_week3.ipynb",
]

EXPECTED_CHARTS = [
    "week1_cluster_trend.png",
    "week1_peak_window.png",
    "week1_records_per_machine.png",
    "week2_peak_resource_dist.png",
    "week3_rq1_variability_persistence.png",
    "week3_rq2_cpu_mem_mismatch.png",
    "week3_rq3_band_shifts.png",
]


def collect_text_outputs(nb: nbformat.NotebookNode) -> str:
    """Collect stdout and plain-text outputs from all executed notebook cells."""
    chunks: list[str] = []
    for cell in nb.cells:
        for out in cell.get("outputs", []):
            otype = out.get("output_type")
            if otype == "stream":
                chunks.append(out.get("text", ""))
            elif otype in ("execute_result", "display_data"):
                txt = out.get("data", {}).get("text/plain", "")
                if txt:
                    chunks.append(txt)
    return "\n".join(chunks)


def build_clean_env() -> dict[str, str]:
    """Return environment configured for headless Matplotlib and isolated Jupyter dirs."""
    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"
    tmp_root = Path(tempfile.gettempdir()) / "os_trace_repro"
    mpl_dir = tmp_root / "mplconfig"
    ipy_dir = tmp_root / "ipython"
    mpl_dir.mkdir(parents=True, exist_ok=True)
    ipy_dir.mkdir(parents=True, exist_ok=True)
    env.setdefault("MPLCONFIGDIR", str(mpl_dir))
    env.setdefault("IPYTHONDIR", str(ipy_dir))
    return env


def run_quality_script(env: dict[str, str]) -> float:
    """Run week1_quality_check.py and validate core summary assertions."""
    script = ROOT / "week1_quality_check.py"
    start = time.perf_counter()
    proc = subprocess.run(
        [sys.executable, str(script)],
        cwd=str(ROOT),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    elapsed = time.perf_counter() - start
    if proc.returncode != 0:
        raise RuntimeError(
            f"week1_quality_check.py failed (exit {proc.returncode}):\n{proc.stderr}"
        )
    stdout = proc.stdout
    for expected in ["0.00h – 4.00h", "34.8% / 54.4%", "22.4% / 46.3%"]:
        if expected not in stdout:
            raise AssertionError(f"Expected '{expected}' in week1_quality_check.py output")
    return elapsed


def run_notebook(nb_name: str, env: dict[str, str]) -> tuple[float, str]:
    """Execute one notebook top-to-bottom via nbclient."""
    nb_path = ROOT / nb_name
    nb = nbformat.read(nb_path, as_version=4)
    old_env = os.environ.copy()
    os.environ.update(env)
    start = time.perf_counter()
    try:
        client = NotebookClient(
            nb,
            timeout=240,
            kernel_name="python3",
            resources={"metadata": {"path": str(ROOT)}},
        )
        client.execute()
    finally:
        os.environ.clear()
        os.environ.update(old_env)
    elapsed = time.perf_counter() - start
    return elapsed, collect_text_outputs(nb)


def main() -> int:
    print("=== os-2026-alibaba-trace Reproducibility Verification ===")
    for path in REQUIRED_DATA:
        if not path.exists():
            print(f"[FAIL] Missing required data file: {path}")
            return 1
        print(f"[OK] Found data file: {path.name} ({path.stat().st_size:,} bytes)")

    env = build_clean_env()

    t_script = run_quality_script(env)
    print(f"[PASS] week1_quality_check.py ({t_script:.2f}s)")

    nb_checks = {
        "explore_week1.ipynb": ["187,963", "1310"],
        "explore_week2.ipynb": ["187962"],
        "explore_week3.ipynb": ["0.1062", "0.824", "0.422", "78.5", "71.1"],
    }

    for nb_name in NOTEBOOKS:
        elapsed, output_text = run_notebook(nb_name, env)
        for token in nb_checks[nb_name]:
            if token not in output_text:
                raise AssertionError(f"Expected '{token}' in {nb_name} outputs")
        print(f"[PASS] {nb_name} ({elapsed:.2f}s)")

    for chart in EXPECTED_CHARTS:
        chart_path = ROOT / chart
        if not chart_path.exists() or chart_path.stat().st_size == 0:
            print(f"[FAIL] Missing or empty chart: {chart}")
            return 1
        print(f"[OK] Chart verified: {chart} ({chart_path.stat().st_size:,} bytes)")

    print("\nAll reproducibility checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
