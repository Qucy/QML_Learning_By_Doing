from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler as Sampler
from qiskit.visualization import plot_histogram
import numpy as np

def initialize_s(qc, qubits):
    """Apply H-gate to all qubits to create superposition |s>"""
    for q in qubits:
        qc.h(q)

def oracle_11(qc):
    """
    Oracle for state |11>.
    A Controlled-Z gate flips the phase of |11> only.
    Input: |00> -> |00>
           |01> -> |01>
           |10> -> |10>
           |11> -> -|11>
    """
    qc.cz(0, 1)

def diffuser(qc):
    """
    Diffuser (Inversion about the mean).
    Circuit: H -> X -> Multi-Controlled Z -> X -> H
    For 2 qubits: H, H -> X, X -> CZ -> X, X -> H, H
    """
    # Apply H to all
    qc.h([0, 1])
    # Apply X to all
    qc.x([0, 1])
    
    # Multi-controlled Z (for 2 qubits, it's just CZ)
    qc.cz(0, 1)
    
    # Apply X to all
    qc.x([0, 1])
    # Apply H to all
    qc.h([0, 1])

def run_grover_2qubits():
    print("\n--- Simulating Grover's Search (Target: |11>) ---")
    
    qc = QuantumCircuit(2)
    
    # 1. Initialization |s>
    initialize_s(qc, [0, 1])
    qc.barrier()
    
    # 2. Oracle (Mark |11>)
    oracle_11(qc)
    qc.barrier()
    
    # 3. Diffuser (Amplify Amplitude)
    diffuser(qc)
    qc.barrier()
    
    # 4. Measurement
    qc.measure_all()
    
    # Run
    sampler = Sampler()
    job = sampler.run([qc])
    result = job.result()
    quasi_dist = result[0].data.meas.get_counts()
    
    counts = quasi_dist
    print(f"Measurement probabilities: {counts}")
    
    # For 2 qubits, 1 iteration is optimal and should give probability 1.0 for |11>
    if counts.get('11', 0) > 0.99:
        print("✅ Success! Found state |11> with ~100% probability.")
    else:
        print("❌ Something went wrong. Probability is not concentrated on |11>.")

if __name__ == "__main__":
    run_grover_2qubits()
