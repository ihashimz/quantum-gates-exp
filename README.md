# Introduction to Quantum Gates: Building Basic Quantum Circuits

**Student:** Hashim Mabtuk Habtur (g202312650)  
**University:** King Fahd University of Petroleum & Minerals  
**Instructor:** Prof. Alawi Alsaggaf  
**Course:** Computer Engineering  

## Project Overview

This project demonstrates fundamental quantum computing concepts through 4 comprehensive experiments, each following the pedagogical structure of **Concept → Code → Proof**:

1. **Pauli-X Gate** - Quantum NOT operation
2. **Hadamard Gate** - Superposition creation
3. **Bell State** - Quantum entanglement
4. **Composite Circuit** - Gate composition

## Files

- `quantum_experiments_clean.ipynb` - Main presentation notebook with all experiments
- `requirements.txt` - Python dependencies
- `README.md` - This documentation

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Jupyter Notebook
- Git (for version control)

### Installation

1. **Clone or download this branch:**
   ```bash
   git clone <repository-url>
   cd quantum-gates
   ```

2. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch Jupyter:**
   ```bash
   jupyter notebook quantum_experiments_clean.ipynb
   ```

## Experiment Details

### Experiment 1: Pauli-X Gate
- **Concept**: Quantum NOT operation with deterministic state flip
- **Theory**: |0⟩ → |1⟩ with 100% probability
- **Implementation**: Single qubit X gate followed by measurement

### Experiment 2: Hadamard Gate
- **Concept**: Creation of quantum superposition
- **Theory**: |0⟩ → (|0⟩ + |1⟩)/√2 with 50% probability each
- **Implementation**: Single qubit H gate with statistical analysis

### Experiment 3: Bell State
- **Concept**: Quantum entanglement between two qubits
- **Theory**: |Φ⁺⟩ = (|00⟩ + |11⟩)/√2 with perfect correlation
- **Implementation**: H gate + CNOT gate sequence

### Experiment 4: Composite Circuit
- **Concept**: Gate composition and quantum algebra
- **Theory**: H→X→H→CNOT sequence resulting in |00⟩
- **Implementation**: Multi-gate circuit demonstrating gate identities

## Technical Specifications

### Dependencies
- **qiskit**: Quantum computing framework
- **qiskit-aer**: High-performance quantum simulator
- **matplotlib**: Scientific visualization
- **numpy**: Numerical computations
- **jupyter**: Interactive notebook environment

### Statistical Analysis
- **Sample Size**: 1024 measurement shots per experiment
- **Confidence Level**: 95% statistical confidence intervals
- **Validation**: Theory vs. experimental comparison for all results

### Visualization
- **Circuit Diagrams**: Professional quantum circuit representations
- **Measurement Results**: Histogram visualizations with statistical analysis
- **Comparative Analysis**: Theory vs. experimental side-by-side plots

## Key Learning Outcomes

### Scientific Understanding
- Quantum superposition and measurement collapse
- Quantum entanglement and non-local correlations
- Fundamental quantum gate operations
- Born rule and probability interpretation

### Technical Skills
- IBM Qiskit programming framework
- Quantum circuit design and simulation
- Statistical analysis of quantum measurements
- Scientific data visualization

### Mathematical Concepts
- Matrix representations of quantum gates
- Complex amplitude manipulation
- Probability theory in quantum mechanics
- Linear algebra applications

## Results Summary

All experiments successfully validate quantum mechanical predictions:

- **Pauli-X**: 100% state flip |0⟩ → |1⟩
- **Hadamard**: ~50% probability distribution (superposition)
- **Bell State**: >95% entanglement correlation
- **Composite**: 100% |00⟩ outcome (gate algebra validation)

## Usage for Presentation

1. **Clear all outputs** before presentation: Cell → All Output → Clear
2. **Run cells sequentially** during demonstration
3. **Explain concepts** before executing each experiment
4. **Highlight results** that match theoretical predictions

## Future Extensions

Potential areas for project expansion:
- Additional quantum gates (Y, Z, phase gates)
- Quantum algorithms (Deutsch-Jozsa, Grover)
- Error analysis and noise modeling
- Real quantum hardware implementation

## References

- IBM Qiskit Documentation: https://qiskit.org/documentation/
- Nielsen & Chuang: "Quantum Computation and Quantum Information"
- Quantum mechanics and linear algebra foundations

## License

This project is created for educational purposes as part of coursework at King Fahd University of Petroleum & Minerals.