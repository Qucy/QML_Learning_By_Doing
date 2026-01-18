# Quantum Machine Learning (QML) Learning Journey

## 🎯 Purpose
The main purpose of this repository is to document my journey from intermediate Quantum Computing concepts into the world of Quantum Machine Learning (QML). It serves as a personal knowledge base, a tracker for my learning progress, and a collection of hands-on coding experiments.

Guided by the wisdom of **"温故而知新"** (Reviewing the old to understand the new), this repo will bridge my previous Qiskit knowledge with advanced QML applications.

## 🚀 Status
- **Started**: 2026-01-18
- **Current Focus**: Setting up the learning roadmap and environment.

---

## �️ Learning Roadmap

This roadmap is designed to transition from static algorithms (like Grover's) to variational, trainable quantum circuits.

### Phase 1: The Bridge – From Static to Variational
*Goal: Move from fixed algorithms to hybrid quantum-classical loops.*

- [ ] **Review: Oracle-Based Algorithms**
  - Revisit Grover’s Algorithm and Deutsch-Jozsa.
  - Understand how "Oracles" encode problems and how Phase Kickback works.
- [ ] **Parameterized Quantum Circuits (PQC)**
  - Learn to use `QuantumCircuit` with `Parameter` objects in Qiskit.
  - Understand the **Ansatz** (trial wavefunction) concepts: `RealAmplitudes` and `EfficientSU2`.
  - **Coding Task**: Create a circuit where rotation angles $\theta$ are variable and measure output probability changes.

### Phase 2: Theoretical Core – The Variational Paradigm
*Goal: Understand how to "train" a quantum circuit.*

- [ ] **Variational Quantum Eigensolver (VQE)**
  - The "Hello World" of hybrid algorithms.
  - Understand the loop: Quantum State Prep -> Measurement -> Classical Optimizer -> Update Parameters.
- [ ] **Classical Optimization Strategies**
  - Gradient-free: COBYLA, SPSA.
  - Gradient-based: Gradient Descent, Adam.
- [ ] **Data Encoding (Feature Maps)**
  - How to turn classical vectors into quantum states.
  - Techniques: Basis Encoding, Angle Encoding, Amplitude Encoding (`ZZFeatureMap`).

### Phase 3: QML Architectures (Qiskit Machine Learning)
*Goal: Build and train specific QML models.*

- [ ] **Quantum Kernels (QSVC)**
  - Using quantum computers to calculate the inner product (similarity) in high-dimensional Hilbert space.
  - Key Metric: Fidelity.
- [ ] **Quantum Neural Networks (QNNs)**
  - **EstimatorQNN**: Returns expectation values (Regression/Classification).
  - **SamplerQNN**: Returns bitstring probabilities (Generative models).

### Phase 4: Practical Implementation & Case Studies
*Goal: Apply concepts to standard datasets.*

- [ ] **Case Study 1: Iris Dataset (Classification)**
  - **Task**: Classify Iris flower species using **VQC (Variational Quantum Classifier)**.
  - **Focus**: Dimensionality reduction (PCA) to fit data onto 2-4 qubits.
- [ ] **Case Study 2: MNIST (Image Classification)**
  - **Task**: Binary classification of handwritten digits (e.g., 0 vs 1).
  - **Focus**: Feature mapping for image data and dealing with "Barren Plateaus".

---

## 🛠️ Projects & Experiments Structure

The repository is organized into the following modules:

- **`00_Review_and_Basics`**: Refresher on Oracles, Superdense Coding, and basic Qiskit flow.
- **`01_PQC_and_Gradients`**: Experiments with Parameterized Quantum Circuits and calculating gradients.
- **`02_Simple_VQE`**: Implementing VQE from scratch to understand the optimization loop.
- **`03_Quantum_Kernels`**: Using `FidelityQuantumKernel` for classification tasks.
- **`04_QNN_Project`**: Building and training Quantum Neural Networks on real data.

## 📦 Resources

- **Libraries**:
  - `qiskit`: Core quantum development kit.
  - `qiskit-machine-learning`: QML primitives and models.
  - `qiskit-algorithms`: Optimizers and built-in algorithms.
  - `scikit-learn`: For dataset loading and classical preprocessing.
- **References**:
  - Qiskit Machine Learning Course (Qiskit Textbook).
  - "Supervised Learning with Quantum Computers" (Schuld & Petruccione).

---
*Created with the assistance of Trae AI.*
