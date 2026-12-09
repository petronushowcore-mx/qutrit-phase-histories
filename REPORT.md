# What 17 pulses cannot tell you

Maksim Barziankou · Navigational Cybernetics 2.5

[Interactive demonstration](https://petronushowcore-mx.github.io/qutrit-phase-histories/) · [Full study](Study.md) · [Reproduction archive](pilot.zip) · [Citation](CITATION.cff)

## Result

Two schedules of 80 operations contain the same signed phase kicks in two bases. For either schedule, choose one starting point uniformly over the cycle and read one contiguous window. The window distributions are identical through length 17. At length 18 they first differ, with total variation distance 0.05. The two complete schedules act differently. One reduces to the identity and the other retains a commutator.

These statements about windows concern one observation with an unknown starting point. The numerical estimates below use ideal preparation, phase delivery, basis changes and terminal decoding. They are predictions for a proposed experiment.

## Predicted logical readout

For a prepared logical plus state in the seven-qutrit Steane code, the observable is the probability that a terminal decoded logical X outcome differs from the intended outcome. The ordering calculation averages over all 80 cyclic origins.

| Comparison | Setting | Predicted mismatch |
| --- | --- | --- |
| Identity schedule P and commutator schedule Q | 80 operations at 4.4392° per kick | 0% and 0.6113% |
| Identity schedule P and commutator schedule Q | 80 operations at 8.1096° per kick | 0% and 21.1418% |
| Fresh signs and one held sign | 10 intervals at 4.4392°, with a common phase on the seven ions | 0.9780% and 22.6960% |

The third row is a separate time-correlation comparison. Its two arms share the same one-interval coherence, 0.997. The distribution of the accumulated phase depends on when the sign is drawn.

## What to measure

Start with a fixed-reference test on one ion and interleave deliberately compensated controls. Before comparing encoded outcomes, calibrate phase delivery and basis changes on all seven data ions, match pulse timing, and bound leakage and differences between the two readout histories. Use separate calibration to set the predicted contrast and the number of attempts for the 80-operation comparison.

A separate sizing calculation concerns the ten-interval test. At equal preparation acceptance of 639/3100, local Pauli fault probability 0.003 per ion and interval and 5% symmetric readout error, the model gives about 12% power for 256 attempts and about 83% for 2,560. The acceptance fraction is a sensitivity setting taken from a different preparation in Tirler and colleagues' experiment. It does not set the required sample size for the 80-operation comparison.

## Sources and contribution

Ron Chiarello's post prompted this application to qutrits. Tirler and colleagues provide the experimental implementation of the seven-qutrit code and the decoding context. Ringbauer and colleagues provide the earlier multilevel trapped-ion demonstration. The new construction and the predicted readouts are developed in the full study. [Ron Chiarello's post](https://www.linkedin.com/posts/ron-chiarello-phd-529056127_quantumcomputing-quantumphysics-qutrits-share-7533653435074850816-IzZA/) · [Tirler et al.](https://arxiv.org/abs/2611.35242) · [Ringbauer et al.](https://doi.org/10.1038/s41567-022-01658-0)

The structural question comes from earlier work on what an observation of an ordered history preserves. [Identity Does Not Drift, §5.3](https://petronus.eu/blog/identity-does-not-drift/) · [Severance Defect and the Binding Functional, §§3.2–3.3](https://petronus.eu/blog/severance-defect-and-the-binding-functional/) · [Boundary Recomposition with Ordered Witnesses, §§3–4](https://petronus.eu/blog/boundary-recomposition-with-ordered-witnesses/)

## Reproduction and signed materials

Run the exact cyclic-window enumeration with Python 3, then extract the simulator and run the reference checks with Node.js.

```sh
python verify-ordering.py
python -m zipfile -e pilot.zip extracted-pilot
cd extracted-pilot
node reproduce.cjs --quick
node --test test-pilot-analysis.cjs test-ramsey-correlation.cjs
```

The signed study, companion archive and original interactive presentation are identified by [SHA256SUMS](SHA256SUMS). The manifest signed and timestamped on 4 December 2026 is kept unchanged in [signed-2026-12-04](signed-2026-12-04/); its entry for README.md refers to the earlier edition of that file. The [signed presentation](Presentation.html) is in this repository.
