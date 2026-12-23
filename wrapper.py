import subprocess
import sys
import time
import random
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CPP_EXE = os.path.join(BASE_DIR, "SorterCPP.exe")

def run_cpp(numbers):
    data = " ".join(map(str, numbers)) + "\n"
    start = time.perf_counter()
    proc = subprocess.run(
        [CPP_EXE],
        input=data,
        text=True,
        capture_output=True,
        check=True,
    )
    elapsed_ms = (time.perf_counter() - start) * 1000
    result = list(map(int, proc.stdout.split()))
    return result, elapsed_ms, proc.stderr.strip()

def run_python(numbers):
    start = time.perf_counter()
    result = sorted(numbers)
    elapsed_ms = (time.perf_counter() - start) * 1000
    return result, elapsed_ms

def main():
    n = 200_000
    random.seed(42)
    numbers = [random.randint(-1_000_000, 1_000_000) for _ in range(n)]

    cpp_result, cpp_ms, cpp_stderr = run_cpp(numbers)
    py_result, py_ms = run_python(numbers)

    print(f"n = {n}")
    print(f"C++ time (process total): {cpp_ms:.2f} ms")
    print(f"C++ internal stderr:      {cpp_stderr}")
    print(f"Python time (sorted):     {py_ms:.2f} ms")
    print(f"Results match:            {cpp_result == py_result}")

    if cpp_result != py_result:
        print("ERROR: results differ!", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()