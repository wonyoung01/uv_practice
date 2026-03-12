import argparse
import time

import numpy as np
import torch
from rich.progress import track


def hello(name: str) -> str:
    print("Hello function called")
    return f"Hello, {name}!"


if __name__ == "__main__":
    for i in track(range(20), description="For example:"):
        time.sleep(0.05)

    arr = np.arange(10)
    print(arr + 1.0)

    tensor = torch.tensor(arr)
    print(tensor)

    parser = argparse.ArgumentParser(description="Example script")

    parser.add_argument("--name", type=str, default="World", help="Name to greet")
    args = parser.parse_args()
    print(hello(args.name))
