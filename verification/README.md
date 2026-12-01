# Reproducing the finite checks

The analytical proofs in [science/](../README.md#reading-route) establish the dimension-independent claims. These scripts check explicit finite certificates and independently reconstruct selected channel instances from their physical Kraus operators.

From the repository root, with Python 3.10 or later:

```bash
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python verification/verify_results.py --output verification/results.json
OPENBLAS_NUM_THREADS=1 python verification/verify_finite_noisy_boundary.py --output verification/finite_noisy_results.json
```

`OPENBLAS_NUM_THREADS=1` keeps these small matrix calculations predictable; it is not a mathematical requirement. The scripts use NumPy and run offline without an optimization solver. They exit with an error if a check fails, including under Python's optimization flag.

## What is tested

| Check | Finite scope | Purpose |
| --- | --- | --- |
| Physical Kraus enumeration | Qubits with 1–5 cyclic orders; qutrits with 2–3 orders | Reconstruct the normalized Choi state from independent matrix-unit Kraus operators and compare with the closed cyclic formula. |
| Ideal extension | Dimensions 2–6 | Check positivity, trace, both flag marginals, Bell compression norm, symmetric overlap bound and violation at the next integer beyond the threshold. |
| Noisy limiting extension | Dimensions 2–5; zero, half-ceiling and ceiling visibility | Check explicit positive extension blocks and their marginals, and the required negative residual Bell weight above the ceiling. |
| Correlated controllers | Two three-order qubit devices with a two-dimensional preparation ancilla; visibility 0, 0.8 and 1 | Check the receiver simulation on the normalized Choi input, including trace preservation, for a fixed reproducible correlated preparation. |
| Finite noisy examples | Seven order counts from 1 to 1,000,000 | Check the exact affine decomposition, normalization, success probability and both fidelity conventions. |
| Exact finite noisy boundary | Four rational interior thresholds, qubit order-count examples and endpoints in dimensions 2–8 | Check equality and strict inequalities with rational arithmetic. |
| Finite noisy Choi extension and Bell witness | Nine dimension/order-count pairs in dimensions 2–4 | Construct both-receiver Choi extensions just below and exactly at the boundary, then use the eigenvalues of a supporting Bell operator to exclude extensions just above it. |

The raw Kraus calculation is independent of the simplified channel formula. The controller calculation tests the entire finite map via a Choi input rather than one selected target state. Its preparation is generated with a fixed pseudorandom seed; the analytical controller theorem covers all valid preparations.

## Saved result and limitations

[results.json](results.json) records the output, numerical tolerance, NumPy version and SHA256 of the exact verification script. The saved run passed all listed assertions with NumPy 2.3.5 and tolerance $`2\times10^{-11}`$. Small negative eigenvalues at floating-point roundoff are interpreted using that tolerance. [finite_noisy_results.json](finite_noisy_results.json) records the exact threshold fixtures and residuals for the finite noisy Choi construction and witness, together with its own script hash and tolerance.

The calculations do not infer an arbitrary-dimension theorem from a finite sample, estimate quantum or private capacities above the antidegradability boundary, optimize arbitrary permutations, or validate a hardware noise model. The proof files give those boundaries explicitly.

The shared-kernel construction used in the numerical noisy certificate and the separable extension described in the analytical noise proof are two valid extensions of the same residual marginal. A symmetric extension need not be unique.

## Regenerate the explanatory figure

The figure evaluates exact formulas at integer order counts; it does not fit or sample experimental data. Regenerate it with:

```bash
python -m pip install -r requirements-figures.txt
python verification/plot_example.py
```

The saved [SVG](../figures/qubit_dephasing.svg) was generated with Matplotlib 3.10.8. Figure generation is optional and is not needed to run the matrix checks.
