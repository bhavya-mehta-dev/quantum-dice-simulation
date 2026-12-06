# Quantum Dice Simulation

A fair 6-sided dice roll simulated on a quantum circuit using Qiskit.

## How it works
1. A circuit with 3 qubits is created (2^3 = 8 possible states).
2. A Hadamard gate on each qubit puts them in an equal superposition of all 8 states.
3. Measuring the qubits collapses them to one of the 8 states, each with probability 1/8.
4. Rejection sampling: outcomes `000` and `111` are discarded, and states 1 to 6 map to the faces of a die.
5. The probability of each face is compared with the ideal value of 1/6 (about 0.1667).

## Output
Running the script prints the circuit, raw counts, the dice distribution, and saves two images:

- `histogram.png`: distribution of the 6 faces
- `circuit.png`: the quantum circuit

![Histogram](histogram.png)

## Tech Stack
Python · Qiskit · Qiskit Aer (simulator) · Matplotlib

## Run
```bash
pip install -r requirements.txt
python quantum_dice.py
```

## Note
This runs on a classical simulator (Qiskit Aer), not on real quantum hardware.
