# Phase histories with identical 17-slot statistics and distinct logical qutrit readouts

Maksim Barziankou (MxBv) · Navigational Cybernetics 2.5 · 2 December 2026

Two 80-operation schedules apply the same signed phase kicks in two bases. An observer who selects one contiguous window at a uniformly random point in the cycle sees exactly the same distribution in both schedules for every window length through 17. Yet the first schedule gives the identity, and the second leaves a commutator. For a seven-qutrit Steane code prepared in the logical $X$ eigenstate $|+\rangle_L$, the predicted probabilities of a decoded mismatch are 0 and 0.6113% at 4.4392° per kick. The distinction can be made arbitrarily late in the window length by stretching the two words.

## Scope and limits

The window statement concerns one window of commanded symbols at an unknown origin. An observer with synchronized access to several windows acquires joint information outside that statement. The operator calculation assumes ideal phase kicks and basis changes. The numerical readout additionally assumes ideal preparation, a specified terminal decoder, and no leakage, background noise or postselection. All qutrit mismatch rates below are model predictions. The construction provides a laboratory comparison with a known control and a calculable signal.

## A sharp boundary for a cyclic observation

Let the symbols $0,1,2,3$ represent $A,A^{-1},B,B^{-1}$. Take the cyclic words

$$
u=\texttt{0020131011},\qquad v=\texttt{0020110131}.
$$

Replace each symbol by $r\geq1$ consecutive copies, with integer $r$. Each resulting period has $10r$ slots. Both schedules spend $4r$ slots on each sign of $A$ and $r$ on each sign of $B$, so the signed sum vanishes separately in both bases. Choose a starting slot uniformly once per trajectory. A length-$k$ observation is the ordered string beginning there, wrapping around the end of the period.

**Proposition.** The two observation laws agree for every $k\leq 2r+1$. At $k=2r+2$ their total variation distance is $4/(10r)$.

**Proof.** Each unstretched period contains one copy of each of the following ten cyclic triples.

```text
002  011  013  020  100  101  110  131  201  310
```

Condition on the offset within a repeated block. Even from its last slot, a window of length $2r+1$ can touch only that block and its next two neighbours. The substring is a deterministic function of the offset and one of the ten triples, with the same conditional law for both words. At length $2r+2$, precisely the last offset touches four blocks. A quadruple $abcd$ then contributes $a\,b^r c^r\,d$, from which the four symbols can be read at known positions. The quadruples unique to $u$ are `1011`, `1100`, `2013`, `3101`. Those unique to $v$ are `1013`, `1101`, `2011`, `3100`. All other offsets contribute identical measures. The four excess atoms of either sign each have mass $1/(10r)$, giving the stated distance. In particular $2\,0^r1^r\,3$ occurs once for $u$ and never for $v$ because consecutive zeros and ones of the stated lengths between the two distinct boundary symbols force precisely this four-block alignment. For $r=8$ its probabilities are $1/80$ and zero. The first discriminating length is therefore 18 for this pair.

## What survives a full period

On one ion let $A=\operatorname{diag}(1,1,e^{-i\theta})$ and $B=F^\dagger A F$. Here $F$ is the qutrit Fourier transform or its complex conjugate, according to the site's sign in the transversal Fourier gate. The same schedule acts on the seven sites. Put $X=A^r$, $Y=B^r$ and define $[X,Y]=XYX^{-1}Y^{-1}$. In the written, left-to-right group product, cancellation in $u$ gives the empty word. In $v$ the reduced word is $X^2YX^{-1}Y^{-1}X^{-1}=X[X,Y]X^{-1}$. When symbols denote successive physical operations on a column state, the latest operation multiplies on the left. The physical product for $v$ at the displayed origin is therefore $X^{-1}[Y^{-1},X^{-1}]X$.

To see when this operation is detectable in principle, write $P=|2\rangle\langle2|$, $Q=F^\dagger P F$, and $z=e^{-ir\theta}$. Then $X=I+(z-1)P$, $Y=I+(z-1)Q$, and $XY-YX=(z-1)^2(PQ-QP)$. The two rank-one projectors have overlap $\operatorname{tr}(PQ)=1/3$, which gives $PQ\ne QP$. Hence $X$ and $Y$ fail to commute exactly when $z\ne1$. A vector orthogonal to both ranges is fixed by both operators, so a nonidentity commutator also changes a relative phase or state. Changing the start of the period conjugates its product. Identity versus nonidentity survives every cyclic shift, while a fixed preparation and readout can respond differently to different shifts.

The observable below is the probability that logical $X$ readout, after separate majority decoding of the $X$ and $Z$ syndromes, differs from the prepared logical plus outcome. The ordering calculation averages over all 80 cyclic origins. The zero follows exactly from cancellation. We set the kick magnitudes to $\arccos(0.997)$ and $\arccos(0.990)$, or 4.4392° and 8.1096° rounded. These are two specified test settings.

| Schedule comparison | Angle per kick | Information held fixed | Predicted mismatch in the two arms |
|---|---:|---|---:|
| $u$ versus $v$, 80 slots | 4.4392° | Signed totals in both bases and every single-window law through 17 | 0 / 0.6113% |
| $u$ versus $v$, 80 slots | 8.1096° | Same constraints | 0 / 21.1418% |
| Independent versus frozen signs, 10 slots | 4.4392° | Common phase across all ions and the one-slot channel | 0.9780% / 22.6960% |

## Relation to order-sensitive observations in NC2.5

Maksim Barziankou's *Identity Does Not Drift*, §5.3, Corollary 5.3, gives a finite example with identical events, capacity, coverage and budget increments in two schedules. For a fixed covector $(1,0)$ and initial cycle $(1,-1)^T$, the successive scalar pairings are $1\to1\to0$ for event order $B,C$ and $1\to-1\to-1$ for $C,B$. The covector remains nonzero in both cases. The final pairing distinguishes the two walks. Which recorded aspects of an event sequence determine a specified final readout? Here the retained information includes short-window laws, the maps are unitaries, and the observable is a decoded probability. Its value requires the qutrit preparation, dynamics and measurement developed above. [*Identity Does Not Drift*, §5.3](https://petronus.eu/blog/identity-does-not-drift/)

*Severance Defect and the Binding Functional* treats reconstructibility relative to a declared observation channel. Its addendum exhibits two graph traces with the same totals and different first budget crossings. A faithful fold retains the full ordered trace and hence the crossing. In the present construction, fix a window length at most 17 and choose either pulse schedule with equal probability. A single window at a uniformly sampled origin has the same likelihood under both schedules. The posterior odds stay one to one for every observed window, although the two schedules have different modelled logical mismatch probabilities. This comparison concerns the reconstruction of a schedule-dependent readout from a short observation. The quantum prediction follows from the unitary products and decoder in this study. [*Severance Defect and the Binding Functional*, §§3.2–3.3](https://petronus.eu/blog/severance-defect-and-the-binding-functional/) · [*Boundary Recomposition with Ordered Witnesses*, §§3–4](https://petronus.eu/blog/boundary-recomposition-with-ordered-witnesses/)

## Two experimental questions

Ringbauer and colleagues demonstrated coherent control of multilevel trapped ions. Tirler, Heinz and colleagues subsequently implemented the seven-qutrit Steane code and transversal logical Clifford operations. They describe a spectator-level light shift and discuss calibration mismatch and drift during the physical CSUM gate. These experiments motivate testing the coherence of an imposed level-dependent phase and supply the code and decoder used here. Attributing a memory effect to the CSUM mechanism on a particular apparatus would require matching its optical exposure or measuring the transfer independently. [Ringbauer et al., *A universal qudit quantum processor with trapped ions*](https://arxiv.org/abs/2109.06903) · [Tirler et al., *Demonstration of Logical Gates on a Fault-Tolerantly Encoded Logical Qutrit*, Methods and Appendices A–B](https://arxiv.org/html/2611.35242v1)

**Temporal persistence in one basis.** In arm I, redraw a fair sign every interval. In arm F, draw a fair sign once per shot. Both have single-interval coherence $\cos\theta=0.997$. The ten-interval coherences of a single-ion $|0\rangle,|2\rangle$ superposition are $(\cos\theta)^{10}$ and $\cos(10\theta)$, respectively. Their distributions of accumulated signed phase differ. Begin with ten positive, ten negative, and five positive plus five negative kicks, interleaved with zero-shift and deliberately compensated references. A fixed analysis phase should give about 15%, 85% and 50% $Y$-plus for the three schedules at ideal contrast. If a deliberately applied phase disappears with a fixed reference, first resolve the phase convention, visibility or leakage before interpreting an encoded comparison.

The I/F protocol randomizes four attempts per block, two per arm, over a fixed bank of phase words. Its power calculation conditions on that bank. The ideal independent-sign result in the table averages over all sign words. A preparation rejection or a decoded mismatch counts as a failure per attempt. Report acceptance and accepted-only outcomes separately. With equal 81% preparation acceptance, local Pauli fault probability 0.003 per ion and interval, and 5% symmetric logical readout error, 64 blocks give about 81% model power for the two-sided exact randomization test at 5% significance. In the equal $639/3100$ acceptance scenario the same design gives 11.8%. That fraction comes from Tirler et al.'s logical-zero preparation and serves as a sensitivity case. Establish the block count from separate calibration before acquiring the main data. Assess preparation before the intervention and blind to assignment to limit differential acceptance. Record the previous attempt's arm and reset history across block boundaries. Use separately randomized reset controls to bound carryover before treating the exact test as evidence of a phase effect.

**Noncommuting order in two bases.** Run each complete 80-slot period with uniformly chosen origin. Interleave arms, retain cancelling inverse pairs, and match the timing, Fourier-pulse overhead and readout reference. Record the commanded words, arm, origin and execution timing. The identity arm supplies a background reference for its own pulse history. Calibrate known logical outputs through the encoded readout in both histories, retaining the pulse history relevant to the detector. Record or bound leakage and erasure by arm and origin. Predeclare how small the differential readout error must be relative to the anticipated contrast.

**From calibration to the encoded test.** Check phase delivery separately on each of the seven data ions under the intended simultaneous exposure. For the ordering comparison, also calibrate the signed basis changes and inverse pulses on each site. A phase applied only to the probed ion can pass the one-ion controls and be corrected by the code. Use separate calibration for shot sizing. For the 80-slot ordering test, set the predicted contrast and its uncertainty before the main comparison using independently calibrated delivery, phase and readout parameters. Compare the observed contrast minus that prediction with zero, propagating both uncertainties. A resolved discrepancy challenges the calibrated model when the delivery and readout controls pass. A broad interval or an unresolved control leaves the mechanism open. The command-word theorem can be checked directly, independently of either outcome.

## Reproduction

From the directory containing `Study.md`, the standalone enumeration uses Python 3. Extract the companion archive, then run the following PowerShell commands with Node.js available.

```powershell
python verify-ordering.py
python -m zipfile -e pilot.zip pilot
Push-Location -LiteralPath ./pilot
node reproduce.cjs --quick
node qutrit-steane-simulation.cjs 20261206 2 ordering-pilot
node qutrit-pilot-power.cjs --acceptance 0.81 0.81
Pop-Location
```

The archive's `data/reference.json` contains the reference mismatch probabilities. `PILOT.md` specifies acquisition and scoring for I/F. `RAMSEY.md` treats the additional measurements required to infer natural temporal persistence and spatial covariance, including the ambiguity when just one ion pair has been measured.
