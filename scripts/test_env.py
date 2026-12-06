import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from rayfronts.datasets import TartanAirDataset
import torch

dataset = TartanAirDataset(
    path="/data/TartanGround",
    scene_name="Downtown",
    data_partition="Data_diff",
    sequence="P1000",
    load_semseg=True,
    label_file="seg_label_clean.json"
)

print("Total frames:", len(dataset._poses_4x4))

sample = next(iter(dataset))

for key, value in sample.items():
    print(key, value.shape, value.dtype)

depth = sample["depth_img"]
valid = depth[torch.isfinite(depth)]

print("Valid depth pixels:", valid.numel())
if valid.numel() > 0:
    print("Depth min:", valid.min().item())
    print("Depth max:", valid.max().item())

print("Semantic classes:", sample["semseg_img"].unique().numel())
print("Dataset loading successful!")