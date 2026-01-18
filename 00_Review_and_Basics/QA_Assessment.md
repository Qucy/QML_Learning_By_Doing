# Phase 1 Self-Assessment: Theoretical Foundations

Please answer the following questions to verify your understanding of the core concepts.

---

### Question 1: Entanglement
**Scenario**: Alice and Bob share a Bell State $|\Phi^+\rangle = \frac{|00\rangle + |11\rangle}{\sqrt{2}}$.
**Question**: If Alice measures her qubit and gets the result `0`, what is the state of Bob's qubit immediately after?

**Your Answer**:
> [Write your answer here]

---

### Question 2: Phase Kickback
**Scenario**: You have a CNOT gate.
- Control qubit state: $|+\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}$
- Target qubit state: $|-\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}}$
**Question**: After applying the CNOT, what happens to the state of the **control** qubit? Explain why this is important for algorithms like Deutsch-Jozsa or Grover.

**Your Answer**:
> [Write your answer here]

---

### Question 3: Oracles & Interference
**Scenario**: In Grover's algorithm, the Oracle $U_f$ marks the solution $|w\rangle$ by applying a phase of -1 (i.e., $U_f |w\rangle = -|w\rangle$).
**Question**: If the Oracle just flips a phase, the probabilities $|\alpha|^2$ don't change immediately. Why do we need the **Diffuser** operator afterwards? What does it physically do to the amplitudes?

**Your Answer**:
> [Write your answer here]
