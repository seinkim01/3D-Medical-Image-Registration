# 3D-Medical-Image-Registration-Toolkit

Traditional and Deep Learning-Based Approaches for 3D MRI Registration

---

## 📌 Overview

This repository provides a **comprehensive study and implementation of 3D medical image registration techniques**, combining:

- **Traditional registration** using Optical Flow and SimpleITK
- **Deep learning-based registration** using the VoxelMorph framework

The project focuses on **3D MRI brain volumes** and includes both **voxel-wise deformation** and **label-based centroid analysis** to quantitatively and qualitatively evaluate registration performance.

> 📍 This work was conducted during a research internship at **Samsung Medison Co., Ltd. — AI Vision Cell** and has been reorganized for reproducibility, research, and portfolio purposes.

---

## 🧠 Key Features

- 3D deformable image registration (MRI)
- Optical Flow–based classical registration (SimpleITK)
- Learning-based registration using VoxelMorph
- Label-based centroid extraction and displacement analysis
- 3D visualization of registration results (PyVista)
- Modular and extensible structure for research experiments

---

## 📂 Repository Structure

```
.
├── opticalflow3d/
│   ├── centroid_extract.py
│   └── opticalflow3d_visualization/
│
├── voxelmorph/
│   ├── setup.py
│   ├── train.py
│   ├── inference.py
│   ├── make_list_us.py
│   └── scripts/
│       └── tf/
│           └── train.py
│
├── data/
│   ├── fixed/
│   ├── moving/
│   └── labels/
│
├── model/
│   └── outputs/
│
├── train_list_3d.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/3D-Medical-Image-Registration-Toolkit.git
cd 3D-Medical-Image-Registration-Toolkit
```

### 2. Install Dependencies

```bash
pip install numpy scipy nibabel SimpleITK pyvista opencv-python tensorflow
```

> **Recommended environment**
> - Python ≥ 3.7  
> - CUDA + cuDNN (for GPU-based VoxelMorph training)

---

## 🧩 Method 1: Traditional Optical Flow Registration

### 📍 Description

This module performs **3D medical image registration using SimpleITK**, followed by **label-wise centroid extraction** to analyze anatomical displacement after registration.

### 📌 Workflow

1. Load fixed and moving 3D MRI volumes (`.nii` / `.nii.gz`)
2. Perform deformable registration using correlation metric
3. Resample moving image to fixed image space
4. Extract centroids from labeled volumes
5. Remove outliers based on spatial constraints
6. Visualize aligned volumes in 3D

### ▶️ Run

```bash
python opticalflow3d/centroid_extract.py
```

### 📊 Output

- Registered 3D MRI volume
- Centroid coordinates before & after registration
- 3D visualization using PyVista

---

## 🤖 Method 2: VoxelMorph (Deep Learning Registration)

### 📍 Description

VoxelMorph is a **CNN-based unsupervised learning framework** for deformable medical image registration.  
This implementation supports **3D MRI volumes** and follows the official VoxelMorph training pipeline.

---

### 🏋️ Training

#### Step 1: Setup

```bash
python3 setup.py
```

#### Step 2: Generate Training List

```bash
python3 make_list_us.py
```

This generates:

```text
train_list_3d.txt
```

#### Step 3: Train Model (CPU)

```bash
python3 ./scripts/tf/train.py \
  --img-list ./train_list_3d.txt \
  --model-dir ./model/outputs
```

#### GPU Version

```bash
python3 ./scripts/tf/train.py \
  --img-list ./train_list_3d.txt \
  --model-dir ./model/outputs \
  --gpu 1
```

---

### 🔍 Inference

```bash
python3 inference.py
```

Outputs:
- Warped MRI volume
- Deformation field
- Registration quality visualization

---

## 📁 Dataset

### Training Dataset
- **Neurite OASIS MRI Dataset**  
  https://github.com/voxelmorph/voxelmorph

### Inference Dataset
- 3D Brain MRI (`.nii` / `.nii.gz`)
- Corresponding label maps for centroid evaluation

> ⚠️ Due to data privacy, datasets are not included in this repository.

---

## 📈 Evaluation & Visualization

- **Voxel-wise deformation fields**
- **Label centroid displacement analysis**
- **3D volume overlay visualization**
- Qualitative comparison between:
  - Classical Optical Flow
  - Learning-based VoxelMorph

---

## 📚 References

- VoxelMorph GitHub  
  https://github.com/voxelmorph/voxelmorph

- **Paper**  
  Guha Balakrishnan et al.,  
  *VoxelMorph: A Learning Framework for Deformable Medical Image Registration*,  
  IEEE Transactions on Medical Imaging, 2019  
  DOI: https://doi.org/10.1109/TMI.2019.2897538

---

## 🧑‍💻 Author

- **Seinfinity**  
  Former Medical Imaging R&D Intern  
  **Samsung Medison Co., Ltd. — AI Vision Cell**  
  Research interests:  
  - Medical Image Registration  
  - Computer Vision  
  - Deep Learning for Healthcare  

---

## 📄 License

This project is licensed under the **MIT License**.

---

## ⭐ Notes

This repository is intended for:
- Research reference
- Reproducible experimentation
- Portfolio demonstration in medical imaging & AI

Feel free to fork or cite if helpful.
