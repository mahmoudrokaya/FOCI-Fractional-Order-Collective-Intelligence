import subprocess
import sys
import json
import time
from pathlib import Path

root = Path(r"D:\48\481\New Papers\Fract_Fract_Paper\Experiments")
output = root / "Results" / "CP00_R2"
output.mkdir(parents=True, exist_ok=True)

probe = output / "gpu_probe.py"
results = []

for trial in range(1, 6):
    start = time.perf_counter()
    try:
        p = subprocess.run(
            [sys.executable, str(probe)],
            capture_output=True,
            text=True,
            timeout=120
        )

        record = {
            "trial": trial,
            "completed": True,
            "exit_code": p.returncode,
            "stdout": p.stdout.strip(),
            "stderr": p.stderr.strip(),
            "pass": (
                p.returncode == 0
                and "GPU_OK" in p.stdout.splitlines()
            )
        }

    except Exception as e:
        record = {
            "trial": trial,
            "completed": False,
            "pass": False,
            "error": str(e)
        }

    record["elapsed_seconds"] = round(
        time.perf_counter() - start, 4
    )

    results.append(record)
    print(json.dumps(record, indent=2), flush=True)

summary = {
    "trials": len(results),
    "successful_trials": sum(r["pass"] for r in results),
    "gpu_pass": all(r["pass"] for r in results),
    "results": results
}

report = output / "gpu_validation_corrected.json"
report.write_text(
    json.dumps(summary, indent=2),
    encoding="utf-8"
)

print(json.dumps(summary, indent=2))
print("Report saved:", report)
