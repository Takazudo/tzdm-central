"""Run the two independent, receipt-checked site projections within the host hook."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import subprocess
import sys


def assemble(target):
    # These commands write disjoint directories. Neither consumes the other’s
    # output. The host must see both successful exits before accepting the site.
    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs = [pool.submit(subprocess.run, [sys.executable, "-B", "-m", module, "--output", target],
                            check=True, stdout=subprocess.PIPE, text=True)
                for module in ("prototype.index.build", "prototype.pcb.check")]
        for job in jobs:
            print(job.result().stdout, end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True)
    assemble(parser.parse_args().output)
