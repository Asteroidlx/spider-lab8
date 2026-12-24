# -*- coding: utf-8 -*-
"""依次运行实践7 的 6 个任务，并把控制台输出写入 logs/taskN.txt。

用法：
    python run_all.py          # 运行全部任务
    python run_all.py 2 4 6    # 只运行指定任务
"""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOGS = ROOT / "logs"
LOGS.mkdir(exist_ok=True)

ENV = os.environ.copy()
ENV["PYTHONIOENCODING"] = "utf-8"
ENV["PYTHONUTF8"] = "1"
PY = sys.executable

TASKS = {
    1: [[PY, "-m", "pip", "install", "playwright"],
        [PY, "-m", "playwright", "install", "chromium"],
        [PY, "-m", "playwright", "--version"],
        [PY, "task1_env_check.py"]],
    2: [[PY, "task2_open_page.py"]],
    3: [[PY, "task3_mode_compare.py"]],
    4: [[PY, "task4_screenshot_info.py"]],
    5: [[PY, "task5_context_isolation.py"]],
    6: [[PY, "task6_shanghairanking.py"]],
}


def run(task, commands, timeout=1200):
    parts = []
    for cmd in commands:
        shown = " ".join(cmd).replace(str(PY), "python")
        parts.append("PS %s> %s" % (ROOT, shown))
        t0 = time.time()
        r = subprocess.run(cmd, cwd=str(ROOT), env=ENV, timeout=timeout,
                           capture_output=True)
        out = r.stdout.decode("utf-8", errors="replace").replace("\r\n", "\n")
        err = r.stderr.decode("utf-8", errors="replace").replace("\r\n", "\n")
        text = out.rstrip("\n")
        if err.strip():
            text = (text + "\n" + err).strip("\n")
        if text:
            parts.append(text)
        print("[task%d] %s -> exit %d, %.1fs" %
              (task, shown, r.returncode, time.time() - t0))
        if r.returncode != 0:
            print(text[-1000:])
    (LOGS / ("task%d.txt" % task)).write_text("\n".join(parts) + "\n",
                                               encoding="utf-8")
    print("wrote", LOGS / ("task%d.txt" % task))


if __name__ == "__main__":
    args = sys.argv[1:] or ["all"]
    if "all" in args:
        chosen = sorted(TASKS)
    else:
        chosen = [int(a) for a in args if a in TASKS]
    for t in chosen:
        run(t, TASKS[t])
