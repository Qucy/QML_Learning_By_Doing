from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler as Sampler
from qiskit.result import QuasiDistribution
import numpy as np

def create_bell_pair():
    """Creates a Bell pair (|00> + |11>) / sqrt(2)"""
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    return qc

def encode_message(qc, qubit, message):
    """
    Encodes a 2-bit message into the qubit.
    message: str, '00', '01', '10', or '11'
    """
    if message == '00':
        pass  # Identity
    elif message == '10':
        qc.x(qubit)
    elif message == '01':
        qc.z(qubit)
    elif message == '11':
        qc.z(qubit)
        qc.x(qubit)
    else:
        raise ValueError("Invalid message. Must be '00', '01', '10', or '11'")

def decode_message(qc):
    """Decodes the message using Bell measurement"""
    qc.cx(0, 1)
    qc.h(0)
    return qc

def run_superdense_coding(message):
    print(f"\n--- Simulating Superdense Coding for message: {message} ---")
    
    # 1. Charlie prepares Bell Pair
    qc = create_bell_pair()
    qc.barrier()
    
    # 2. Alice encodes her message
    # Alice holds qubit 0, Bob holds qubit 1
    encode_message(qc, 0, message)
    qc.barrier()
    
    # 3. Alice sends qubit to Bob (Logical step, in circuit it's just passing wires)
    
    # 4. Bob decodes
    decode_message(qc)
    qc.measure_all()
    
    # 5. Run simulation
    sampler = Sampler()
    job = sampler.run([qc])
    result = job.result()
    quasi_dist = result[0].data.meas.get_counts()
    
    # Convert quasi-distribution to bitstring
    counts = quasi_dist
    print(f"Measured counts: {counts}")
    
    measured_message = max(counts, key=counts.get)
    # Qiskit bitstring is q1q0. 
    # Our encoding: 
    # message='00' -> result='00'
    # message='10' (Z) -> result='10' (q1=1, q0=0? No, let's verify output)
    # Actually, standard superdense coding:
    # 00 -> |00>
    # 01 -> |01>
    # 10 -> |10>
    # 11 -> |11>
    # Let's see what we get.
    
    print(f"Sent: {message} -> Received: {measured_message}")
    
    if message == measured_message:
        print("✅ Success!")
    else:
        print(f"❌ Failed! (Expected {message}, got {measured_message})")
        # Note: If this fails, we might need to swap the bit interpretation 
        # based on Qiskit's Little Endian ordering.

if __name__ == "__main__":
    # Test all possible messages
    for msg in ['00', '01', '10', '11']:
        run_superdense_coding(msg)
