
"""
FOCI Research Project
CP00-R1: Computational Resource and Environment Audit

Purpose:
    Hardware inventory
    Software inventory
    Runtime compatibility testing
    Computational benchmarking
    Parallel processing assessment
    Experimental environment recommendations

Python: 3.10+
Platform: Windows
"""

import os
import sys
import json
import time
import shutil
import platform
import subprocess
import tempfile
import traceback
import importlib.metadata
import multiprocessing as mp

from pathlib import Path
from datetime import datetime
from concurrent.futures import ProcessPoolExecutor


# ============================================================
# 01. CONFIGURATION
# ============================================================

ROOT = Path(
    r"D:\48\481\New Papers\Fract_Fract_Paper\Experiments"
)

CODE_DIR = ROOT / "Code"
DATA_DIR = ROOT / "Data"
RESULTS_DIR = ROOT / "Results"

OUTPUT_DIR = RESULTS_DIR / "CP00_R1"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

SEED = 4812026

PACKAGES = {
    "numpy": "numpy",
    "scipy": "scipy",
    "pandas": "pandas",
    "networkx": "networkx",
    "scikit-image": "skimage",
    "scikit-learn": "sklearn",
    "Pillow": "PIL",
    "matplotlib": "matplotlib",
    "seaborn": "seaborn",
    "psutil": "psutil",
    "joblib": "joblib",
    "numba": "numba",
    "threadpoolctl": "threadpoolctl",
    "pytest": "pytest",
    "highspy": "highspy",
    "pymetis": "pymetis",
    "ortools": "ortools",
    "cvxpy": "cvxpy",
    "pyarrow": "pyarrow",
    "h5py": "h5py",
    "torch": "torch",
    "tensorflow": "tensorflow",
    "cupy": "cupy",
    "dask": "dask",
    "ray": "ray",
    "mpi4py": "mpi4py",
    "optuna": "optuna",
    "statsmodels": "statsmodels",
    "tqdm": "tqdm",
    "pyyaml": "yaml",
    "requests": "requests"
}

ERRORS = []


# ============================================================
# 02. GENERAL UTILITIES
# ============================================================

def log(message):
    stamp = datetime.now().isoformat(timespec="seconds")
    line = f"[{stamp}] {message}"
    print(line, flush=True)

    with open(
        OUTPUT_DIR / "audit.log",
        "a",
        encoding="utf-8"
    ) as f:
        f.write(line + "\n")


def save_json(filename, data):
    path = OUTPUT_DIR / filename

    with open(path, "w", encoding="utf-8") as f:
        json.dump(
            data,
            f,
            indent=2,
            ensure_ascii=False,
            default=str
        )


def run_command(command, timeout=60):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=timeout
        )

        return {
            "status": (
                "PASS" if result.returncode == 0
                else "FAILED"
            ),
            "returncode": result.returncode,
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip()
        }

    except Exception as exc:
        return {
            "status": "ERROR",
            "error": str(exc)
        }


def powershell(command, timeout=60):
    return run_command(
        [
            "powershell.exe",
            "-NoProfile",
            "-NonInteractive",
            "-Command",
            command
        ],
        timeout=timeout
    )


def gib(value):
    return round(value / (1024 ** 3), 3)


def safe_test(name, function):
    log(f"Starting: {name}")

    try:
        result = function()

        log(f"Completed: {name}")

        return {
            "status": "PASS",
            "result": result
        }

    except Exception as exc:
        error = {
            "test": name,
            "error": str(exc),
            "traceback": traceback.format_exc()
        }

        ERRORS.append(error)
        log(f"FAILED: {name}: {exc}")

        return {
            "status": "FAILED",
            **error
        }


# ============================================================
# 03. SYSTEM AND HARDWARE INVENTORY
# ============================================================

def audit_system():
    return {
        "timestamp": datetime.now().isoformat(),
        "operating_system": platform.system(),
        "release": platform.release(),
        "version": platform.version(),
        "architecture": platform.machine(),
        "processor": platform.processor(),
        "python_version": sys.version,
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_base_prefix": sys.base_prefix,
        "virtual_environment": (
            sys.prefix != sys.base_prefix
        ),
        "logical_processors": os.cpu_count(),
        "windows_details": powershell(
            "Get-CimInstance Win32_OperatingSystem | "
            "Select-Object Caption,Version,BuildNumber,"
            "OSArchitecture | ConvertTo-Json"
        )
    }


def audit_cpu():
    result = {
        "logical_processors": os.cpu_count(),
        "windows_cpu": powershell(
            "Get-CimInstance Win32_Processor | "
            "Select-Object Name,Manufacturer,"
            "NumberOfCores,NumberOfLogicalProcessors,"
            "MaxClockSpeed,L2CacheSize,L3CacheSize | "
            "ConvertTo-Json"
        )
    }

    try:
        import psutil

        result["physical_cores"] = psutil.cpu_count(
            logical=False
        )

        result["logical_cores"] = psutil.cpu_count(
            logical=True
        )

        frequency = psutil.cpu_freq()

        if frequency:
            result["frequency_mhz"] = frequency._asdict()

        result["cpu_utilization_percent"] = (
            psutil.cpu_percent(interval=1)
        )

        result["process_cpu_affinity"] = (
            psutil.Process().cpu_affinity()
        )

    except Exception as exc:
        result["psutil_error"] = str(exc)

    return result


def audit_memory():
    result = {
        "windows_memory": powershell(
            "Get-CimInstance Win32_PhysicalMemory | "
            "Select-Object Capacity,Speed,"
            "ConfiguredClockSpeed,Manufacturer | "
            "ConvertTo-Json"
        )
    }

    try:
        import psutil

        memory = psutil.virtual_memory()
        swap = psutil.swap_memory()

        result.update({
            "total_ram_gib": gib(memory.total),
            "available_ram_gib": gib(memory.available),
            "used_ram_gib": gib(memory.used),
            "memory_utilization_percent": memory.percent,
            "swap_total_gib": gib(swap.total),
            "swap_used_gib": gib(swap.used)
        })

    except Exception as exc:
        result["psutil_error"] = str(exc)

    return result


def audit_gpu():
    result = {
        "windows_gpu": powershell(
            "Get-CimInstance Win32_VideoController | "
            "Select-Object Name,AdapterRAM,"
            "DriverVersion,VideoProcessor | "
            "ConvertTo-Json"
        )
    }

    result["nvidia_smi"] = run_command(
        [
            "nvidia-smi",
            "--query-gpu=name,memory.total,memory.free,"
            "driver_version,utilization.gpu",
            "--format=csv,noheader"
        ],
        timeout=20
    )

    result["cuda_compiler"] = run_command(
        ["nvcc", "--version"],
        timeout=20
    )

    return result


def audit_storage():
    drives = []

    for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        drive = Path(f"{letter}:\\")

        if drive.exists():
            try:
                usage = shutil.disk_usage(drive)

                drives.append({
                    "drive": str(drive),
                    "total_gib": gib(usage.total),
                    "used_gib": gib(usage.used),
                    "free_gib": gib(usage.free)
                })

            except Exception as exc:
                drives.append({
                    "drive": str(drive),
                    "error": str(exc)
                })

    return {
        "drives": drives,
        "physical_disks": powershell(
            "Get-PhysicalDisk | "
            "Select-Object FriendlyName,MediaType,"
            "BusType,Size,HealthStatus | ConvertTo-Json"
        )
    }


# ============================================================
# 04. EXPERIMENTAL DIRECTORY VALIDATION
# ============================================================

def audit_directories():
    records = []

    for name, directory in {
        "root": ROOT,
        "code": CODE_DIR,
        "data": DATA_DIR,
        "results": RESULTS_DIR
    }.items():

        record = {
            "name": name,
            "path": str(directory),
            "exists": directory.exists(),
            "writable": False
        }

        if directory.exists():
            try:
                with tempfile.NamedTemporaryFile(
                    dir=directory,
                    prefix="foci_audit_",
                    delete=True
                ) as f:
                    f.write(b"FOCI write test")
                    f.flush()

                record["writable"] = True

                usage = shutil.disk_usage(directory)
                record["free_gib"] = gib(usage.free)

            except Exception as exc:
                record["error"] = str(exc)

        records.append(record)

    return records


# ============================================================
# 05. SOFTWARE INVENTORY AND IMPORT TESTS
# ============================================================

def audit_packages():
    records = []

    for distribution, module in PACKAGES.items():

        record = {
            "package": distribution,
            "module": module
        }

        try:
            record["version"] = (
                importlib.metadata.version(distribution)
            )
            record["installed"] = True

        except importlib.metadata.PackageNotFoundError:
            record["installed"] = False
            record["version"] = None
            record["runtime_status"] = "NOT_INSTALLED"

            records.append(record)
            continue

        # Separate process protects the main audit from
        # DLL errors, native crashes and import timeouts.

        code = (
            "import importlib; "
            f"m = importlib.import_module({module!r}); "
            "print('IMPORT_OK')"
        )

        start = time.perf_counter()

        test = run_command(
            [sys.executable, "-c", code],
            timeout=90
        )

        record["import_seconds"] = round(
            time.perf_counter() - start,
            4
        )

        record["runtime_status"] = (
            "PASS"
            if test.get("status") == "PASS"
            and "IMPORT_OK" in test.get("stdout", "")
            else "FAILED"
        )

        record["runtime_details"] = test
        records.append(record)

        log(
            f"{distribution}: "
            f"{record['runtime_status']}"
        )

    return records


def audit_python_tools():
    return {
        "pip_version": run_command(
            [sys.executable, "-m", "pip", "--version"]
        ),
        "pip_check": run_command(
            [sys.executable, "-m", "pip", "check"],
            timeout=120
        ),
        "git": run_command(["git", "--version"]),
        "conda": run_command(["conda", "--version"]),
        "python_launcher": run_command(["py", "-0p"]),
        "cmake": run_command(["cmake", "--version"]),
        "ninja": run_command(["ninja", "--version"])
    }


def audit_environment_variables():
    names = [
        "OMP_NUM_THREADS",
        "MKL_NUM_THREADS",
        "OPENBLAS_NUM_THREADS",
        "NUMEXPR_NUM_THREADS",
        "BLIS_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
        "CUDA_VISIBLE_DEVICES",
        "CUDA_PATH",
        "VIRTUAL_ENV",
        "CONDA_DEFAULT_ENV",
        "PYTHONHASHSEED"
    ]

    return {
        name: os.environ.get(name)
        for name in names
    }


# ============================================================
# 06. ISOLATED COMPUTATIONAL BENCHMARKS
# ============================================================

BENCHMARKS = {

    "dense_matrix": r"""
import json
import time
import numpy as np

rng = np.random.default_rng(4812026)
n = 1200

a = rng.random((n, n))
b = rng.random((n, n))

start = time.perf_counter()
c = a @ b
elapsed = time.perf_counter() - start

print(json.dumps({
    "matrix_size": n,
    "seconds": elapsed,
    "gflops": (2 * n**3) / max(elapsed, 1e-12) / 1e9,
    "finite_result": bool(np.isfinite(c).all())
}))
""",

    "sparse_matrix": r"""
import json
import time
import numpy as np
from scipy import sparse

rng = np.random.default_rng(4812026)

n = 50000
m = 500000

rows = rng.integers(0, n, m)
cols = rng.integers(0, n, m)
values = rng.random(m)

a = sparse.csr_matrix(
    (values, (rows, cols)),
    shape=(n, n)
)

x = rng.random(n)

start = time.perf_counter()

for _ in range(50):
    y = a @ x

elapsed = time.perf_counter() - start

print(json.dumps({
    "vertices": n,
    "nonzero_entries": int(a.nnz),
    "repetitions": 50,
    "total_seconds": elapsed,
    "seconds_per_operation": elapsed / 50,
    "finite_result": bool(np.isfinite(y).all())
}))
""",

    "graph_processing": r"""
import json
import time
import networkx as nx

start = time.perf_counter()

g = nx.barabasi_albert_graph(
    10000, 3, seed=4812026
)

construction = time.perf_counter() - start

start = time.perf_counter()
connected = nx.is_connected(g)
components = nx.number_connected_components(g)
analysis = time.perf_counter() - start

print(json.dumps({
    "vertices": g.number_of_nodes(),
    "edges": g.number_of_edges(),
    "construction_seconds": construction,
    "analysis_seconds": analysis,
    "connected": connected,
    "components": components
}))
""",

    "graph_partitioning": r"""
import json
import time
import networkx as nx

g = nx.barabasi_albert_graph(
    1000, 3, seed=4812026
)

start = time.perf_counter()

a, b = nx.community.kernighan_lin_bisection(
    g,
    max_iter=10,
    seed=4812026
)

elapsed = time.perf_counter() - start

print(json.dumps({
    "vertices": len(g),
    "partition_sizes": [len(a), len(b)],
    "cut": nx.cut_size(g, a, b),
    "seconds": elapsed,
    "valid": (
        len(a.intersection(b)) == 0
        and len(a.union(b)) == len(g)
    )
}))
""",

    "scipy_milp": r"""
import json
import time
import numpy as np

from scipy.optimize import milp
from scipy.optimize import Bounds
from scipy.optimize import LinearConstraint

c = np.array([-3.0, -2.0])

constraints = LinearConstraint(
    [[2.0, 1.0]],
    [-np.inf],
    [4.0]
)

start = time.perf_counter()

result = milp(
    c=c,
    integrality=np.ones(2),
    bounds=Bounds([0, 0], [1, 3]),
    constraints=constraints,
    options={"time_limit": 15}
)

elapsed = time.perf_counter() - start

print(json.dumps({
    "success": bool(result.success),
    "status": int(result.status),
    "message": result.message,
    "objective": (
        float(result.fun)
        if result.fun is not None else None
    ),
    "solution": (
        result.x.tolist()
        if result.x is not None else None
    ),
    "seconds": elapsed,
    "expected_objective": -7.0,
    "correct": (
        result.fun is not None
        and abs(result.fun + 7.0) < 1e-8
    )
}))
""",

    "image_processing": r"""
import json
import time
import numpy as np

from skimage.segmentation import slic

rng = np.random.default_rng(4812026)
image = rng.random((512, 512, 3))

start = time.perf_counter()

segments = slic(
    image,
    n_segments=256,
    compactness=10,
    start_label=0,
    channel_axis=-1
)

elapsed = time.perf_counter() - start

print(json.dumps({
    "image_shape": list(image.shape),
    "requested_segments": 256,
    "actual_segments": int(len(np.unique(segments))),
    "seconds": elapsed
}))
""",

    "fractional_memory": r"""
import json
import time
import numpy as np

alpha = 0.5
horizon = 50
channels = 5000

rng = np.random.default_rng(4812026)

history = rng.random(
    (channels, horizon + 1)
)

weights = np.ones(horizon + 1)

for k in range(1, horizon + 1):
    weights[k] = (
        weights[k-1] * (k-1+alpha) / k
    )

weights /= weights.sum()

start = time.perf_counter()

for _ in range(100):
    result = history @ weights

elapsed = time.perf_counter() - start

print(json.dumps({
    "channels": channels,
    "horizon": horizon,
    "fractional_order": alpha,
    "repetitions": 100,
    "seconds": elapsed,
    "normalized_weights": float(weights.sum()),
    "bounded": bool(
        np.all(result >= 0)
        and np.all(result <= 1)
    )
}))
""",

    "numba": r"""
import json
import time
import numpy as np
from numba import njit

@njit
def operation(x):
    total = 0.0
    for i in range(x.size):
        total += x[i] * x[i]
    return total

x = np.ones(1000000)

start = time.perf_counter()
result = operation(x)
first = time.perf_counter() - start

start = time.perf_counter()
result = operation(x)
second = time.perf_counter() - start

print(json.dumps({
    "compilation_and_execution_seconds": first,
    "compiled_execution_seconds": second,
    "correct": bool(result == 1000000.0)
}))
""",

    "blas_configuration": r"""
import json
import numpy as np
from threadpoolctl import threadpool_info

print(json.dumps({
    "threadpools": threadpool_info()
}))
""",

    "torch_gpu": r"""
import json
import torch

result = {
    "torch_version": torch.__version__,
    "cuda_available": torch.cuda.is_available(),
    "cuda_version": torch.version.cuda,
    "device_count": torch.cuda.device_count()
}

if torch.cuda.is_available():
    result["device_name"] = torch.cuda.get_device_name(0)

    x = torch.ones(
        (256, 256),
        device="cuda"
    )

    y = x @ x
    torch.cuda.synchronize()

    result["gpu_operation_correct"] = bool(
        torch.all(y == 256).item()
    )

print(json.dumps(result))
"""
}


def audit_benchmarks():
    results = {}

    for name, code in BENCHMARKS.items():

        log(f"Benchmark: {name}")

        test = run_command(
            [sys.executable, "-c", code],
            timeout=120
        )

        if test.get("status") == "PASS":
            try:
                lines = test["stdout"].splitlines()
                test["metrics"] = json.loads(lines[-1])

            except Exception:
                test["metrics_parse_error"] = True

        results[name] = test

    return results


# ============================================================
# 07. CONTROLLED STORAGE BENCHMARK
# ============================================================

def benchmark_storage():
    size_mib = 64
    block = b"\x01" * (1024 * 1024)

    usage = shutil.disk_usage(OUTPUT_DIR)

    if usage.free < 1024 ** 3:
        return {
            "status": "SKIPPED",
            "reason": "Less than 1 GiB free storage"
        }

    path = OUTPUT_DIR / "_temporary_storage_test.bin"

    try:
        start = time.perf_counter()

        with open(path, "wb") as f:
            for _ in range(size_mib):
                f.write(block)

            f.flush()
            os.fsync(f.fileno())

        write_seconds = time.perf_counter() - start

        start = time.perf_counter()

        with open(path, "rb") as f:
            while f.read(1024 * 1024):
                pass

        read_seconds = time.perf_counter() - start

        return {
            "test_size_mib": size_mib,
            "write_seconds": write_seconds,
            "read_seconds": read_seconds,
            "write_mib_per_second": (
                size_mib / max(write_seconds, 1e-12)
            ),
            "read_mib_per_second": (
                size_mib / max(read_seconds, 1e-12)
            ),
            "note": (
                "Read performance may reflect OS caching."
            )
        }

    finally:
        path.unlink(missing_ok=True)


# ============================================================
# 08. MULTIPROCESSING BENCHMARK
# ============================================================

def cpu_worker(iterations):
    start = time.perf_counter()

    value = 0

    for i in range(iterations):
        value += (i * i + 17) % 100003

    return {
        "value": value,
        "seconds": time.perf_counter() - start,
        "pid": os.getpid()
    }


def benchmark_parallel():
    logical = os.cpu_count() or 1

    worker_options = [
        w for w in [1, 2, 4, 8, 12, 16]
        if w <= logical
    ]

    try:
        import psutil

        available = gib(
            psutil.virtual_memory().available
        )

        worker_options = [
            w for w in worker_options
            if w <= max(1, int(available / 0.5))
        ]

    except Exception:
        worker_options = [
            w for w in worker_options if w <= 4
        ]

    tasks = 16
    iterations = 500000
    records = []

    for workers in worker_options:

        log(f"Parallel test: {workers} workers")

        start = time.perf_counter()

        try:
            with ProcessPoolExecutor(
                max_workers=workers,
                mp_context=mp.get_context("spawn")
            ) as executor:

                results = list(
                    executor.map(
                        cpu_worker,
                        [iterations] * tasks
                    )
                )

            elapsed = time.perf_counter() - start

            records.append({
                "workers": workers,
                "tasks": tasks,
                "seconds": elapsed,
                "distinct_processes": len({
                    r["pid"] for r in results
                }),
                "correct": (
                    len({
                        r["value"] for r in results
                    }) == 1
                ),
                "status": "PASS"
            })

        except Exception as exc:
            records.append({
                "workers": workers,
                "status": "FAILED",
                "error": str(exc)
            })

    valid = [
        r for r in records
        if r["status"] == "PASS"
        and r.get("correct")
    ]

    if valid:
        baseline = valid[0]["seconds"]

        for r in valid:
            r["speedup"] = (
                baseline / max(r["seconds"], 1e-12)
            )

            r["parallel_efficiency"] = (
                r["speedup"] / r["workers"]
            )

        best = min(
            valid,
            key=lambda r: r["seconds"]
        )

    else:
        best = None

    return {
        "records": records,
        "best_observed_configuration": best,
        "note": (
            "Fixed total workload; includes Windows "
            "process startup overhead. Not a final "
            "FOCI worker recommendation."
        )
    }


# ============================================================
# 09. DATA INVENTORY
# ============================================================

def audit_data_inventory():
    records = []

    if not DATA_DIR.exists():
        return {
            "status": "MISSING_DATA_DIRECTORY"
        }

    for directory in sorted(DATA_DIR.iterdir()):

        if not directory.is_dir():
            continue

        files = 0
        size = 0
        extensions = {}
        unreadable = 0

        for path in directory.rglob("*"):

            if not path.is_file():
                continue

            try:
                files += 1
                size += path.stat().st_size

                ext = path.suffix.lower() or "(none)"

                extensions[ext] = (
                    extensions.get(ext, 0) + 1
                )

            except OSError:
                unreadable += 1

        records.append({
            "directory": directory.name,
            "files": files,
            "size_gib": gib(size),
            "extensions": extensions,
            "unreadable": unreadable
        })

    return records


# ============================================================
# 10. PRELIMINARY ENVIRONMENT RECOMMENDATIONS
# ============================================================

def recommendations(report):
    cpu = report.get("cpu", {}).get("result", {})
    memory = report.get("memory", {}).get("result", {})

    logical = cpu.get(
        "logical_cores",
        os.cpu_count() or 1
    )

    physical = cpu.get("physical_cores") or logical

    affinity = cpu.get("process_cpu_affinity")

    if affinity:
        logical = min(logical, len(affinity))

    available = memory.get("available_ram_gib")

    if available is None:
        available = 2.0

    reserved = max(2.0, available * 0.25)
    usable = max(0.0, available - reserved)

    # Initial conservative planning assumption.
    # Actual memory per worker must be measured later.

    estimated_worker_ram = 1.5

    ram_limited_workers = max(
        1,
        int(usable / estimated_worker_ram)
    )

    initial_workers = max(
        1,
        min(
            4,
            physical,
            logical,
            ram_limited_workers
        )
    )

    package_records = report.get(
        "packages", {}
    ).get("result", [])

    required = [
        "numpy",
        "scipy",
        "pandas",
        "networkx",
        "scikit-image",
        "Pillow",
        "matplotlib",
        "psutil",
        "joblib",
        "threadpoolctl",
        "pytest"
    ]

    package_status = {
        p["package"]: p.get("runtime_status")
        for p in package_records
    }

    missing = [
        p for p in required
        if package_status.get(p) == "NOT_INSTALLED"
    ]

    failed = [
        p for p in required
        if package_status.get(p) != "PASS"
        and p not in missing
    ]

    return {
        "initial_worker_count": initial_workers,
        "available_ram_gib": available,
        "reserved_ram_gib": reserved,
        "estimated_ram_per_worker_gib": (
            estimated_worker_ram
        ),
        "blas_threads_per_worker": 1,
        "required_missing_packages": missing,
        "required_failed_packages": failed,
        "gpu_policy": (
            "Optional; enable only for suitable "
            "validated computational mechanisms."
        ),
        "environment_policy": (
            "Do not install or upgrade packages "
            "until audit review."
        ),
        "notes": [
            "Worker memory assumption is provisional.",
            "Measure real FOCI peak memory in pilots.",
            "Avoid nested parallelism.",
            "Preserve the original Python environment.",
            "Use isolated environments for incompatible "
            "experimental branches."
        ]
    }


# ============================================================
# 11. MAIN AUDIT
# ============================================================

def main():
    overall_start = time.perf_counter()

    log("=" * 65)
    log("FOCI CP00-R1 RESOURCE AUDIT")
    log("=" * 65)

    report = {
        "checkpoint": "CP00-R1",
        "root": str(ROOT),
        "seed": SEED,
        "started": datetime.now().isoformat()
    }

    tests = [
        ("system", audit_system),
        ("cpu", audit_cpu),
        ("memory", audit_memory),
        ("gpu", audit_gpu),
        ("storage", audit_storage),
        ("directories", audit_directories),
        ("packages", audit_packages),
        ("python_tools", audit_python_tools),
        ("environment_variables", audit_environment_variables),
        ("benchmarks", audit_benchmarks),
        ("storage_benchmark", benchmark_storage),
        ("parallel_benchmark", benchmark_parallel),
        ("data_inventory", audit_data_inventory)
    ]

    for index, (name, function) in enumerate(tests, 1):

        report[name] = safe_test(name, function)

        save_json(
            f"{index:02d}_{name}.json",
            report[name]
        )

        # Intermediate checkpoint protects earlier
        # results if the audit is interrupted.

        save_json("00_partial_report.json", report)

    report["recommendations"] = recommendations(report)
    report["errors"] = ERRORS

    report["elapsed_seconds"] = round(
        time.perf_counter() - overall_start,
        3
    )

    report["completed"] = datetime.now().isoformat()

    save_json(
        "14_environment_recommendations.json",
        report["recommendations"]
    )

    save_json("15_errors.json", ERRORS)
    save_json("16_complete_report.json", report)

    freeze = run_command(
        [sys.executable, "-m", "pip", "freeze"],
        timeout=120
    )

    if freeze.get("status") == "PASS":
        (
            OUTPUT_DIR / "17_requirements_snapshot.txt"
        ).write_text(
            freeze["stdout"],
            encoding="utf-8"
        )
    else:
        save_json("17_requirements_error.json", freeze)

    summary = {
        "checkpoint": "CP00-R1",
        "status": "AUDIT_COMPLETED_REVIEW_REQUIRED",
        "elapsed_seconds": report["elapsed_seconds"],
        "logical_processors": os.cpu_count(),
        "memory": report["memory"],
        "recommendations": report["recommendations"],
        "top_level_errors": len(ERRORS),
        "output_directory": str(OUTPUT_DIR)
    }

    save_json("18_summary.json", summary)

    log("Audit completed.")
    log(json.dumps(summary, indent=2, default=str))

    archive = shutil.make_archive(
        str(RESULTS_DIR / "CP00_R1_Resource_Audit"),
        "zip",
        root_dir=OUTPUT_DIR
    )

    print("\nResults archive:")
    print(archive)


if __name__ == "__main__":
    mp.freeze_support()
    main()
