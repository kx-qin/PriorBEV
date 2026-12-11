# PriorBEV: Vertical Context Guided BEV Perception for Indoor 3D Object Detection

This is the official implementation of the paper "PriorBEV: Vertical Context Guided BEV Perception for Indoor 3D Object Detection" (published in ..) .

---

## Performance Comparison

- We compare PriorBEV with representative indoor 3D object detection methods on the SUN RGB-D dataset.

<p align="center">
  <img src="./fig/l1.png"
       width="95%"
       alt="Performance comparison of indoor 3D object detection methods on SUN RGB-D">
</p>


## Overview

- PriorBEV is a BEV-based framework for indoor multimodal
3D object detection.

<p align="center">
  <img src="./fig/p1.png" width="95%">
</p>

---

## Results

### SUN RGB-D
| Method | Backbone | mAP@0.25 | mAP@0.50 |
|---|---:|---:|---:|
| PriorBEV | ConvNeXt-Base | 68.4 | 52.2 |
| PriorBEV* | ConvNeXt-XLarge | **69.7** | **53.9** |

<p align="center">
  <img src="./fig/s1.png" width="95%">
</p>

### ARKitScenes and Objectron

| Method | Backbone | ARKitScenes AP3D | Objectron AP3D |
|---|---|---:|---:|
| PriorBEV | ConvNeXt-Base | 41.9 | **60.5** |
| PriorBEV* | ConvNeXt-XLarge | **43.5** | 59.2 |

<p align="center">
  <img src="./fig/s2.png" width="95%">
</p>

---

## Table of Contents:
1. [Repository Structure](#Structure)
2. [Installation](#Installation)
3. [Dataset Preparation](#data)
4. [Training](#Training)
5. [Evaluation](#Evaluation)
6. [License](#License)
7. [Citing](#Citing)

## Repository Structure<a name="structure"></a>

```text
PriorBEV/
├── configs/                 # Model and training configurations
├── data_preparation/        # Dataset conversion/preparation scripts
├── model/
│   ├── data/                # Dataset registration, mapping and loading
│   ├── evaluation/          # Omni3D-style evaluation
│   ├── modeling/            # PriorBEV architecture and modules
│   ├── solver/              # Optimizer, scheduler and checkpoint utilities
│   └── util/                # Shared utilities
├── tools/
│   └── train_net.py         # Training and evaluation entry point
├── voxel_pooling/           # Custom voxel pooling operator
├── install_env.sh           # Environment setup script
└── setup_voxel_pooling.py   # Build script for voxel pooling
```

---

## Installation

The provided environment script can be used as a starting point:

```bash
bash install_env.sh
```

---

## Dataset Preparation<a name="data"></a>
The generated dataset folder should look like:

datasets/

├── ARKitScenes/

├── MM-Omni3D/

├── SUNRGBD/

└── objection/

The preparation scripts are:

```text
data_preparation/
├── sunrgbd_prepare.py
├── arkitscenes_prepare.py
└── objectron_prepare.py
```

Update the dataset-root arguments and placeholder paths in each script to match your local data locations before execution. In particular:

- `sunrgbd_prepare.py` reads SUN RGB-D split annotations and raw RGB-D data, and generates the corresponding point-cloud data and converted annotations.
- `arkitscenes_prepare.py` reads Omni3D-format annotations together with the ARKitScenes raw metadata, images, and depth data, and generates point clouds.
- `objectron_prepare.py` reads Omni3D-format annotations and Objectron metadata; the Objectron schema/protobuf definitions must be available in the Python environment.

The dataset registration code also expects the dataset statistics file `datasets/MM-Omni3D/stats.json`. Make sure it is present along with the converted split JSON files and all referenced image, depth, and point-cloud files.

A simplified directory layout is shown below; exact subdirectories and filenames must agree with the paths stored in the JSON annotations and with the preparation scripts:

```text
datasets/
├── Omni3D/
│   ├── SUNRGBD_*.json
│   ├── ARKitScenes_*.json
│   └── Objectron_*.json
├── MM-Omni3D/
│   ├── stats.json
│   ├── SUNRGBD_*.json
│   ├── ARKitScenes_*.json
│   └── Objectron_*.json
├── SUNRGBD/                 # Original RGB-D data and generated point clouds
├── ARKitScenes/             # Original images/depth/metadata and point clouds
└── Objectron/               # Objectron data and metadata
```

The `file_path`, `depth_file_path`, and point-cloud paths in the JSON files are resolved relative to the dataset root used by the loader. Verify these paths before starting a long training run.

---

## Training
For training PriorBEV, you can follow the script command template as follows:
```bash
python tools/train_net.py \
  --config-file configs/PriorBEV.yaml \
  --num-gpus 10 \
  --num-machines 1 \
  --machine-rank 0 \
  --dist-url tcp://127.0.0.1:12345 \
  OUTPUT_DIR output/PriorBEV
```
---

## Evaluation
For evaluating PriorBEV, you can follow the script command template as follows:
```bash
python tools/train_net.py \
  --eval-only \
  --config-file configs/PriorBEV.yaml \
  OUTPUT_DIR output/PriorBEV \
  MODEL.WEIGHTS output/PriorBEV/model_recent.pth
```

---
## License

## Citing

If you find this work useful, please cite the PriorBEV paper. Replace the author and publication fields below with the final bibliographic information before publishing the repository:

```bibtex
@article{priorbev,
  title   = {PriorBEV: Vertical Context Guided BEV Perception for Indoor 3D Object Detection},
  author  = {<Authors>},
  journal = {<Journal or Conference>},
  year    = {<Year>}
}
```
