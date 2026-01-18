# Review & Basics: From Gates to Oracles

## 🎯 Objective
This phase serves as the "Warm-up" (温故) before diving into QML. The goal is not just to run code, but to deeply understand **Quantum Interference** and **Oracles**, as these are the ancestors of "loss functions" and "cost landscapes" in Quantum Machine Learning.

---

## 📅 Detailed Plan

### 1. Superdense Coding (The Power of Entanglement)
**Why**: QML often uses entanglement to capture correlations between data features. Superdense coding is the simplest proof of entanglement's utility.
- **Concept**: Transmit 2 classical bits using 1 qubit.
- **Key Gates**: `H`, `CNOT` (Bell State Prep), `X`, `Z` (Encoding).

### 2. Grover's Algorithm (The Power of Oracles)
**Why**: Grover's algorithm finds a "marked" item. In QML, we often "search" for optimal parameters. The "Oracle" here is a black-box function $f(x)$ that flips the phase of the solution. This is conceptually similar to how a neural network "learns" a function.
- **Concept**: Amplitude Amplification.
- **Key Components**: Initialization -> Oracle (Phase Flip) -> Diffuser (Inversion about Mean).

---

## 🧪 Self-Assessment (QA)

Before moving to code, try to answer these questions mentally:

1.  **Entanglement**: If Alice and Bob share a Bell State $|\Phi^+\rangle = \frac{|00\rangle + |11\rangle}{\sqrt{2}}$, and Alice measures her qubit as `0`, what is the state of Bob's qubit?
2.  **Phase Kickback**: If I apply a CNOT gate where the control is in state $|+\rangle$ and target is in state $|-\rangle$, what happens to the control qubit? (Hint: This is crucial for Deutsch-Jozsa and Grover).
3.  **Oracles**: In Grover's algorithm, the oracle marks the solution $|w\rangle$ by applying a phase of -1. Mathematically, $U_f |x\rangle = (-1)^{f(x)} |x\rangle$. Why do we need the "Diffuser" operator afterwards?

---

## 💻 Coding Tasks

We will implement two Python scripts.

### Task 1: `superdense_coding.py`
**Goal**: Simulate the full protocol.
1.  **Setup**: Create a Bell Pair shared by Alice and Bob.
2.  **Encode**: Alice encodes a random 2-bit message (e.g., '10') by applying gates to *her* qubit.
3.  **Transmit**: Alice sends her qubit to Bob.
4.  **Decode**: Bob performs a Bell Measurement on both qubits.
5.  **Verify**: Assert that the measured result matches Alice's message.

### Task 2: `grover_search.py` (2-Qubit)
**Goal**: Find the state $|11\rangle$ (index 3) in a 2-qubit system.
1.  **Init**: Start in superposition $|++\rangle$.
2.  **Oracle**: Create a diagonal matrix or circuit that flips the sign of $|11\rangle$ only.
3.  **Diffuser**: Implement the "Inversion about the mean" operator $2|s\rangle\langle s| - I$.
4.  **Run**: Measure and check if probability of $|11\rangle$ is 100%.

---

## 🚀 How to Run
```bash
# Task 1
python superdense_coding.py

# Task 2
python grover_search.py
```
