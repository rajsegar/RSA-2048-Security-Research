# RSA-2048 Security Research

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Research](https://img.shields.io/badge/Research-Cryptography-purple)
![Platform](https://img.shields.io/badge/Platform-Kali_Linux-blue)
![Status](https://img.shields.io/badge/Status-Ongoing-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## Is RSA-2048 Really Broken?

An independent scientific investigation into RSA cryptography, integer factorisation complexity, artificial intelligence-assisted cryptographic research and quantum computing threats.

**Researcher:** Rajsegar Alagarathnam  
**Qualification:** MSc Cyber Security — University of Sunderland  
**Research commenced:** December 2026

## Research Objectives

- Investigate the mathematical foundations of RSA.
- Examine the computational complexity of integer factorisation.
- Benchmark small synthetic integer factorisation experiments.
- Validate RSA-2048 encryption and decryption.
- Investigate quantum computing threats to classical cryptography.
- Explore post-quantum cryptographic migration.
- Produce reproducible scientific evidence.

## Research Hypothesis

Increasing the size of appropriately selected RSA moduli increases the computational difficulty of classical factorisation. Quantum algorithms potentially change this security assumption, subject to practical hardware limitations.

## Research Environment

- Kali Linux
- Python 3
- Cryptography
- SymPy
- NumPy
- Pandas
- Matplotlib
- Git and GitHub

## Laboratory Experiments

| Experiment | Description |
|---|---|
| Lab 01 | Mathematical foundations of textbook RSA |
| Lab 02 | Small-integer trial division benchmark |
| Lab 03 | RSA-2048 encryption and OAEP validation |
| Lab 04 | Scientific data visualisation |

## Installation

```bash
git clone https://github.com//RSA-2048-Security-Research.git
cd RSA-2048-Security-Research

python3 -m venv venv
source venv/bin/activate

python -m pip install -r requirements.txt
```

## Running the Experiments

```bash
python 01_rsa_mathematics.py
python 02_factorisation_benchmark.py
python 03_rsa2048_validation.py
python 04_visualise_results.py
```

## Mathematical Model

The RSA modulus is calculated as:

`N = p × q`

Euler's totient:

`φ(N) = (p - 1)(q - 1)`

Private exponent:

`d = e⁻¹ mod φ(N)`

Textbook encryption:

`C = Mᵉ mod N`

Textbook decryption:

`M = Cᵈ mod N`

Production RSA requires secure padding, randomness and implementation practices.

## Experimental Evidence

The repository contains terminal outputs, benchmark datasets and information about the experimental environment.

### Factorisation Complexity

![Factorisation Complexity](graphs/factorisation_complexity.png)

### Computational Workload

![Computational Workload](graphs/computational_workload.png)

## Scientific Limitations

These experiments use small synthetic integers to demonstrate elementary factorisation complexity.

Trial division benchmarks cannot establish the practical feasibility of factoring RSA-2048 using advanced classical or quantum algorithms.

Successful RSA-2048 encryption and decryption does not constitute proof of cryptographic security or demonstrate a cryptographic break.

## Scientific References

- Rivest, Shamir and Adleman (1978). A Method for Obtaining Digital Signatures and Public-Key Cryptosystems.
- Shor (1995). Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer. https://arxiv.org/abs/quant-ph/9508027
- Gidney and Ekerå (2021). How to Factor 2048 Bit RSA Integers in 8 Hours Using 20 Million Noisy Qubits. https://doi.org/10.22331/q-2021-04-15-433
- Gidney (2025). How to Factor 2048 Bit RSA Integers with Less Than a Million Noisy Qubits. https://arxiv.org/abs/2505.15917
- RFC 8017 — PKCS #1: RSA Cryptography Specifications. https://www.rfc-editor.org/rfc/rfc8017.html
- NIST Post-Quantum Cryptography Project. https://csrc.nist.gov/projects/post-quantum-cryptography

## Ethical Research Statement

All experiments are conducted locally using synthetic data and independently generated cryptographic material for educational and scientific purposes.

## Researcher

Rajsegar Alagarathnam

- MSc Cyber Security
- Cybersecurity Researcher
- Applied Cryptography and Vulnerability Research

[LinkedIn](https://www.linkedin.com/in/rajsegar-alagarathnam/) | [Medium](https://medium.com/@RajPhantomVector) | [TryHackMe](https://tryhackme.com/p/Rajsegar)

## License

MIT License
