import time

import numpy as np
import torch
from rich.progress import track

for i in track(range(20), description="For example:"):
    time.sleep(0.05)

arr = np.arange(10)
print(arr + 1)

tensor = torch.tensor(arr)
print(tensor)
