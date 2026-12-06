"""
Quantum Dice Simulation
-----------------------
Simulates a fair 6-sided dice roll on a quantum circuit using Qiskit.

Idea:
  3 qubits -> 2^3 = 8 equally likely outcomes (000 to 111).
  A die has 6 faces, so outcomes 000 (0) and 111 (7) are discarded
  (rejection sampling) and the remaining 1 to 6 map to the die faces.
"""

import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

SHOTS = 8000  # more shots gives a smoother probability distribution

# --- 1. Setup the quantum circuit ---
# 3 qubits (quantum) and 3 classical bits (to store measurement results)
qc = QuantumCircuit(3, 3)

# --- 2. Create superposition (the "roll") ---
# A Hadamard gate on every qubit puts the system in an equal superposition
# of all 8 states, each with probability 1/8.
for i in range(3):
    qc.h(i)

# --- 3. Measurement ---
qc.measure([0, 1, 2], [0, 1, 2])

print("--- Quantum Circuit Diagram (3 Qubits) ---")
print(qc.draw(output="text", fold=-1))

# --- 4. Simulation ---
simulator = Aer.get_backend("qasm_simulator")
job = simulator.run(qc, shots=SHOTS)
result = job.result()
raw_counts = result.get_counts(qc)

# --- 5. Post-processing: map 8 states to a 6-sided die ---
dice_counts = {str(face): 0 for face in range(1, 7)}
rejected_shots = 0

for binary_outcome, count in raw_counts.items():
    value = int(binary_outcome, 2)  # e.g. '101' -> 5
    if 1 <= value <= 6:
        dice_counts[str(value)] = count
    else:
        rejected_shots += count  # '000' (0) and '111' (7) are discarded

accepted_shots = SHOTS - rejected_shots

# --- 6. Results ---
print(f"\nTotal simulated rolls (shots): {SHOTS}")
print(f"Raw 3-qubit outcomes: {raw_counts}")
print(f"Rejected shots ('000' and '111'): {rejected_shots}")
print(f"6-sided dice outcomes: {dice_counts}")

print("\n--- Probability Distribution for 6-Sided Dice Faces ---")
for face, count in dice_counts.items():
    if accepted_shots > 0:
        probability = count / accepted_shots
        print(f"Face {face}: {probability:.4f} (ideal: 0.1667)")

# --- 7. Plots (saved as images, then shown) ---
hist_fig = plot_histogram(
    dice_counts,
    title=f"Quantum 6-Sided Dice Roll Outcomes ({accepted_shots} accepted shots)",
)
hist_fig.savefig("histogram.png", bbox_inches="tight")

circuit_fig = qc.draw(output="mpl", style={"fontsize": 10})
circuit_fig.savefig("circuit.png", bbox_inches="tight")

plt.show()
