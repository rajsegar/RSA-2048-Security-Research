# RSA-2048 Security Research

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Platform](https://img.shields.io/badge/Platform-Kali_Linux-blue)
![Research](https://img.shields.io/badge/Research-Cryptography-purple)
![Status](https://img.shields.io/badge/Experiments-Completed-green)

## Is RSA-2048 Really Broken?

An independent scientific investigation into RSA cryptography,
integer factorisation, AI-assisted cryptographic research
and emerging quantum computing threats.

**Researcher:** Rajsegar Alagarathnam
**Qualification:** MSc Cyber Security
**Research Date:** 17 December 2026

## Research Objectives

- Examine the mathematical foundations of RSA.
- Measure elementary integer factorisation complexity.
- Validate RSA-2048 using OAEP with SHA-256.
- Produce reproducible experimental evidence.
- Investigate the implications of post-quantum cryptography.

## Research Environment

| Component | Specification |
|---|---|
| OS | Kali Linux |
| Processor | AMD Ryzen AI 5 330 |
| Virtual CPUs | 4 |
| RAM | 7.7 GiB |
| Hypervisor | VMware |
| Python | 3.14.8 |
| Cryptography | 51.0.1 |
| Pandas | 3.1.2 |
| Matplotlib | 3.11.2 |

## Laboratory Experiments

| Script | Purpose | Status |
|---|---|---|
| 01_rsa_mathematics.py | Textbook RSA validation | Passed |
| 02_factorisation_benchmark.py | Trial division benchmark | Completed |
| 03_rsa2048_validation.py | RSA-2048 OAEP validation | Passed |
| 04_visualise_results.py | Scientific visualisation | Completed |

## Installation

Create an isolated Python environment:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

## Reproduce the Experiments

```bash
python 01_rsa_mathematics.py
python 02_factorisation_benchmark.py
python 03_rsa2048_validation.py
python 04_visualise_results.py
```

## Experimental Results

| Integer Size | Operations | Median Time (ms) |
|---:|---:|---:|
| 12 bits | 52 | 0.0132 |
| 20 bits | 1008 | 0.1696 |
| 27 bits | 10006 | 1.8155 |
| 34 bits | 100002 | 18.8585 |

The benchmark demonstrated approximately:

- 1,923x increase in divisibility checks.
- 1,429x increase in measured execution time.

## Scientific Visualisations

### Factorisation Execution Time

![Execution Time](graphs/factorisation_complexity.png)

### Computational Workload

![Computational Workload](graphs/computational_workload.png)

## RSA-2048 Validation

```text
RSA-2048 Validation
-------------------
Key size: 2048
Ciphertext bytes: 256
Ciphertexts different: True
Decryption successful: True
All validation tests passed.
```

## Experimental Evidence

- [Mathematical validation](evidence/01_rsa_mathematics.txt)
- [Factorisation benchmark](evidence/02_factorisation_benchmark.txt)
- [RSA-2048 validation](evidence/03_rsa2048_validation.txt)
- [Research environment](evidence/environment.txt)
- [Benchmark dataset](benchmark_results.csv)

## Scientific Findings

The experiments demonstrate the mathematical operation
of RSA and the increasing computational workload of
trial division for the selected synthetic integers.

RSA-OAEP validation confirms successful encryption
and decryption using a freshly generated RSA-2048 key.

## Research Limitations

This research does not demonstrate a practical break
of RSA-2048.

The small-integer benchmark cannot predict the runtime
of advanced classical or quantum factorisation algorithms.

Successful encryption and decryption do not prove
cryptographic security.

Timing results may vary due to virtualisation,
system workload and hardware differences.

## Scientific References

1. Rivest, Shamir and Adleman (1978).
   A Method for Obtaining Digital Signatures
   and Public-Key Cryptosystems.

2. Shor (1995).
   Polynomial-Time Algorithms for Prime Factorization.
   https://arxiv.org/abs/quant-ph/9508027

3. Gidney and Ekera (2021).
   How to Factor 2048 Bit RSA Integers in 8 Hours
   Using 20 Million Noisy Qubits.
   https://doi.org/10.22331/q-2021-04-15-433

4. Gidney (2025).
   How to Factor 2048 Bit RSA Integers with Less
   Than a Million Noisy Qubits.
   https://arxiv.org/abs/2505.15917

5. RFC 8017 - RSA Cryptography Specifications.
   https://www.rfc-editor.org/rfc/rfc8017.html

6. NIST Post-Quantum Cryptography Project.
   https://csrc.nist.gov/projects/post-quantum-cryptography

## Ethical Research Statement

All experiments use locally generated cryptographic
material and synthetic educational data.

## Author

Rajsegar Alagarathnam
MSc Cyber Security | Cybersecurity Researcher

- LinkedIn: https://www.linkedin.com/in/rajsegar-alagarathnam/
- Medium: https://medium.com/@RajPhantomVector
- TryHackMe: https://tryhackme.com/p/Rajsegar

