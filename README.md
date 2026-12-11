# PriorBEV: Vertical Context Guided BEV Perception for Indoor 3D Object Detection

PriorBEV is a **BEV-based multimodal framework for indoor 3D object detection**. It jointly processes RGB images and point clouds, and addresses the loss of vertical geometric information caused by projecting 3D features onto a horizontal Bird's-Eye View (BEV) plane.

Rather than replacing BEV with a perspective representation, PriorBEV preserves the spatial consistency of BEV and retrieves complementary height-related geometric cues from front-view features. The framework introduces two key modules:

- **Quadruple Attention Module (QAM)** enhances 3D image and point-cloud features by modeling channel dependencies and spatial correlations on three orthogonal planes.
- **Vertical Prior Retrieval Module (VPRM)** establishes cross-view correspondences between BEV and front-view features, then retrieves front-view geometric priors to compensate for vertical information weakened by BEV projection.

The method is evaluated on three indoor datasets: **SUN RGB-D**, **ARKitScenes**, and **Objectron**.

---

## Performance Comparison

We compare PriorBEV with representative indoor 3D object detection methods on the SUN RGB-D dataset. The figure illustrates the performance progression in terms of mAP@0.25 and mAP@0.50 from 2019 to 2027.

<p align="center">
  <img src="./fig/l1.png"
       width="95%"
       alt="Performance comparison of indoor 3D object detection methods on SUN RGB-D">
</p>


## Overview

PriorBEV is a BEV-based framework for indoor multimodal
3D object detection.

<p align="center">
  <img src="./fig/p1.png" width="95%">
</p>

**Overview of PriorBEV.** The framework integrates RGB
and point cloud features through QAM, BEV fusion, and
VPRM to recover vertical geometric information.

### Motivation

BEV provides a unified metric representation for multimodal 3D perception, but the projection from voxel space to BEV compresses the vertical dimension. As a result, different vertical structures may be aggregated at the same BEV location, making height-related information difficult to recover from BEV features alone.

Indoor scenes typically involve shorter sensing ranges and more spatially constrained layouts than outdoor autonomous-driving scenes. In this setting, front-view features can retain useful height-related structures, including object contours, vertical boundaries, and height variations. PriorBEV exploits these features as geometric priors while maintaining the spatial organization of BEV.


### Architecture

```mermaid
flowchart TB
    RGB[RGB Image] --> IE[Image Feature Extraction]
    PC[Point Cloud] --> PE[Pillar Encoder and Pillar Scatter]

    IE --> VI[Image 3D Features]
    PE --> VP[Point-cloud Features]

    VI --> QI[QAM]
    VP --> QP[QAM]

    QI --> BM[BEV Merger]
    QP --> BM
    BM --> BEV[BEV Feature]

    VI --> FM[Front Merger]
    VP --> FM
    FM --> FRONT[Front-view Geometric Prior Feature]

    BEV --> VPRM[VPRM: BEV-Front Cross-view Retrieval]
    FRONT --> VPRM
    VPRM --> HEAD[3D Detection Head]
    HEAD --> OUT[3D Bounding Boxes]
```

---

## Results

### SUN RGB-D

PriorBEV is evaluated on SUN RGB-D using ConvNeXt-Base. PriorBEV* uses the stronger ConvNeXt-XLarge backbone.

| Method | Backbone | mAP@0.25 | mAP@0.50 |
|---|---:|---:|---:|
| PriorBEV | ConvNeXt-Base | 68.4 | 52.2 |
| PriorBEV* | ConvNeXt-XLarge | **69.7** | **53.9** |

With ConvNeXt-Base, PriorBEV improves over GLFF3D by 1.4 percentage points at mAP@0.50. PriorBEV* improves over GLFF3D by 0.6 and 3.1 percentage points at mAP@0.25 and mAP@0.50, respectively.

<p align="center">
  <img src="./fig/s1.png" width="95%">
</p>

### ARKitScenes and Objectron

The following results use the mAP@[0.50:0.95] evaluation protocol reported in the paper.

| Method | Backbone | ARKitScenes AP3D | Objectron AP3D |
|---|---|---:|---:|
| PriorBEV | ConvNeXt-Base | 41.9 | **60.5** |
| PriorBEV* | ConvNeXt-XLarge | **43.5** | 59.2 |

<p align="center">
  <img src="./fig/s2.png" width="95%">
</p>

These experiments evaluate generalization across diverse indoor scenes and object-centric detection settings.

### Ablation highlights on SUN RGB-D

| Configuration | mAP@0.25 | mAP@0.50 |
|---|---:|---:|
| Baseline | 58.2 | 31.7 |
| Baseline + QAM (image branch) | 62.0 | 45.4 |
| Baseline + QAM (point-cloud branch) | 67.6 | 51.1 |
| Baseline + VPRM | 67.5 | 50.8 |
| Full PriorBEV | **68.4** | **52.2** |

The ablations show that QAM and VPRM provide complementary benefits: QAM strengthens structured 3D feature learning, while VPRM recovers height-aware geometric cues from the front-view representation.

---

## Repository Structure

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

The project is based on the UniMODE/MM-UniMODE codebase and retains a similar training, evaluation, and data-loading pipeline. The provided environment script can be used as a starting point:

```bash
bash install_env.sh
```

The script installs the main PyTorch, MMCV/MMDetection3D, Detectron2, PyTorch3D, and custom-operator dependencies. Please check the versions against your CUDA environment before installation. Dataset preparation additionally requires the packages used by the corresponding preparation scripts, including Open3D and the Objectron schema/protobuf dependencies; these are not all installed by the current script.

**Important:** the current source archive contains two initialization/launch inconsistencies that should be corrected before running training or evaluation:

1. `model/modeling/meta_arch/__init__.py` imports `MM_UniMODE`, but the supplied model file is `PriorBEV.py`. The import should point to `.PriorBEV` so that the `PriorBEV` architecture is registered.
2. `configs/PriorBEV.yaml` currently sets `MODEL.META_ARCHITECTURE: "MM_UniMODE"`, whereas the registered architecture in `PriorBEV.py` is `PriorBEV`. Set it to `PriorBEV`.
3. The custom argument parser in `model/util/default.py` and the launch call at the end of `tools/train_net.py` do not currently agree: the launch call accesses `args.num_machines` and `args.machine_rank`, which the parser does not define. Align the parser and launch arguments before using the command examples below. The parser currently defines `--config` and `--eval`, rather than Detectron2's `--config-file` and `--eval-only`.

These are source-code issues, not additional PriorBEV model requirements.

---

## Dataset Preparation

PriorBEV uses the Omni3D-style data organization inherited from the original codebase. The three preparation scripts convert dataset annotations and raw sensor data into the format expected by the training pipeline; they are **not standalone dataset downloaders**. You must first obtain the original datasets and the corresponding Omni3D-format annotation files.

The configured datasets are:

- **SUN RGB-D**: the primary benchmark for indoor RGB-D 3D object detection.
- **ARKitScenes**: used to evaluate performance on diverse real-world indoor scenes.
- **Objectron**: used to evaluate object-centric 3D detection across categories such as cups, books, bottles, and shoes.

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

The main configuration is `configs/PriorBEV.yaml`. It defines the multimodal input pipeline, ConvNeXt-Base backbone, detection head, optimizer, learning-rate schedule, and training datasets. The paper reports ConvNeXt-Base results as **PriorBEV** and ConvNeXt-XLarge results as **PriorBEV***.

After correcting the source initialization and argument-parser issues described above, launch training using the argument names supported by the parser you have configured. For reference, the current parser's configuration and evaluation flags are `--config` and `--eval`:

```bash
python tools/train_net.py \
  --config-file configs/PriorBEV.yaml \
  --num-gpus 5 \
  --num-machines 1 \
  --machine-rank 0 \
  --dist-url tcp://127.0.0.1:12345 \
  OUTPUT_DIR output/PriorBEV
```

For multi-node training, the parser and `launch()` call must first be made consistent and supplied with the appropriate machine-count, machine-rank, and distributed URL arguments.

**Resource note:** the supplied configuration sets `SOLVER.IMS_PER_BATCH: 192`. This is the total batch size specified by the configuration, not a promise that the default configuration will fit on a single GPU. Adjust the batch size and learning-rate-related settings for your hardware if necessary; such changes may no longer reproduce the reported paper results exactly.

The configuration currently lists the train and validation splits of all three datasets under `DATASETS.TRAIN`, and the test splits under `DATASETS.TEST`. Preserve this setting when reproducing the supplied configuration; do not assume that the validation splits are held out from training.

Checkpoints are written to the configured output directory. The training code uses `model_recent.pth` for the most recent checkpoint and saves a final checkpoint at the end of training.

---

## Evaluation

Use the same configuration and dataset registration as training, and set `MODEL.WEIGHTS` to the checkpoint to evaluate. With the current parser flag names, the command template is:

```bash
python tools/train_net.py \
  --eval-only \
  --config-file configs/PriorBEV.yaml \
  OUTPUT_DIR output/PriorBEV \
  MODEL.WEIGHTS output/PriorBEV/model_recent.pth
```

Replace `model_recent.pth` with the checkpoint you intend to evaluate. The evaluation pipeline evaluates the datasets listed in `DATASETS.TEST` and writes predictions and evaluation outputs under the output directory.

---

## Acknowledgements

PriorBEV builds upon the training and evaluation pipeline of the UniMODE/MM-UniMODE codebase and uses the Omni3D-style dataset organization. Please also refer to the original projects and the licenses of all third-party dependencies and datasets.

## License

A license file was not included in the supplied PriorBEV source archive. Please add the license applicable to this repository before public release. Do not assume that the license of the upstream UniMODE/MM-UniMODE repository automatically applies to all PriorBEV contributions or bundled components.

## Citation

If you find this work useful, please cite the PriorBEV paper. Replace the author and publication fields below with the final bibliographic information before publishing the repository:

```bibtex
@article{priorbev,
  title   = {PriorBEV: Vertical Context Guided BEV Perception for Indoor 3D Object Detection},
  author  = {<Authors>},
  journal = {<Journal or Conference>},
  year    = {<Year>}
}
```
