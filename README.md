# What 17 pulses cannot tell you

A mathematical construction, a simulation of the seven-qutrit code and a protocol for the first experiment.

Two control programs contain 80 pulses each. They have the same number and sign of operations about each axis. If you choose a random starting point and read from one to 17 consecutive pulse labels, both programs give the same probabilities for every possible fragment. At length 18 a specific fragment appears that occurs in only one of the programs. And when the qutrit passes through the whole cycle, the first program exactly cancels its operations, while the second leaves a rotation. At a step of 8.1096°, in the ideal model the fraction of incorrect logical X readouts is **0% and 21.14%** respectively. This is a prediction that can be tested on an experimental setup.

- [Open the presentation](https://petronushowcore-mx.github.io/qutrit-phase-histories/Presentation.html). A slider changes the window length and recomputes the frequencies over all 80 starting points directly in the browser. The page works without an internet connection.
- [Read the study](Study.md). It contains the proof for an arbitrary length of a run of identical pulses, the physical model, the limitations, the sources and the reproduction procedure.
- [Download the simulator, data and protocol](pilot.zip). The archive describes state preparation, decoding, a fixed plan for collecting measurements and the calculation of the required number of attempts.
- [Check the combinatorics separately](verify-ordering.py). Python 3 with the standard library is enough for this.

## What has already been contributed

A published mathematical work of NC2.5 gives an example in which the composition of events and the costs coincide, while a permutation changes the final reading. Here we chose two pulse sequences, determined exactly what length of observation is first able to distinguish them, and calculated the response of a specific decoder. The seven-qutrit code and the experimental setup belong to Tirler and colleagues. A laboratory test of the proposed sequences is still to be carried out. [Mathematical basis, Corollary 5.3](https://petronus.eu/blog/identity-does-not-drift/) · [Paper on the experiment](https://arxiv.org/abs/2611.35242)

In the addendum to "Severance Defect and the Binding Functional", equal total costs hide the moment at which a budget is exhausted on a graph. In the qutrit pilot, even a single random window of up to 17 pulses hides the difference between two programs for which the model gives different logical readout results. This is a concrete comparison for a joint experiment. [Addendum to Severance](https://petronus.eu/blog/boundary-recomposition-with-ordered-witnesses/) · [The connection in the presentation](https://petronushowcore-mx.github.io/qutrit-phase-histories/Presentation.html#foundations)

## Which experiment to start with

First, check on a single ion that the applied phase is preserved relative to the final measurement and that pulses of opposite signs compensate each other. For the encoded experiment, check the phase delivery to each of the seven ions under the nominal drive. Then, on known logical outputs, measure the readout errors and leakage after both pulse histories. To compare the two 80-pulse programs, fix the expected difference and its uncertainty from a separate calibration before the main experiment.

In the ten-interval experiment, with a successful-preparation fraction of 20.6% and the given background, 256 attempts give only an 11.8% probability of detecting the model difference on a fixed set of phase words. For the 80-pulse comparison, the number of measurements is calculated separately, after the long sequence has been calibrated.

## Quick reproduction

Run the commands below in the directory of the work. For extraction, choose a directory name that is not already taken. The simulator's text output is compared with the numbers stored in the archive.

```sh
python verify-ordering.py
python -m zipfile -e pilot.zip extracted-pilot
cd extracted-pilot
node reproduce.cjs --quick
node --test test-pilot-analysis.cjs test-ramsey-correlation.cjs
```

For the full comparison, including 3,072 simulated trajectories, run `node reproduce.cjs` in the same place. The power calculation for different series sizes also needs Python with NumPy. File checksums are listed in `SHA256SUMS`.
