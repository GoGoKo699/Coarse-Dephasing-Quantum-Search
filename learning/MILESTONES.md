# Project understanding map

The map has **12 background and preliminaries milestones** and **18 narrative and innovation milestones**. The background builds the reversible query, clean Grover iteration, verification, and bank measurement as a single operational model. The narrative follows the construction and weighted converse for fixed banks, then shows how to choose search regions, bound adaptive strategies and calibrate an instrument with changing measurement resolution.

The [Childs bridge](CHILDS_BRIDGE.md) gives the relevant sections of Andrew M. Childs's *Lecture Notes on Quantum Algorithms* and a worked bank example. The scientific pages supply the project's exact model, proofs, and scope.

| Milestones | Connection established |
|---|---|
| [M01](#m01-the-search-promise)–[M04](#m04-phase-kickback-and-the-marked-projector) | Search promise, resource, bit oracle, and phase kickback |
| [M05](#m05-uniform-state-and-diffusion)–[M09](#m09-address-weights-in-the-clean-comparison) | Grover dynamics, verification, and clean comparisons |
| [M10](#m10-bank-projectors)–[M12](#m12-recorded-noise-and-the-full-search-model) | Coherent banks, pinching, and classical records |
| [M13](#m13-the-event-free-part-of-a-pooled-run)–[M17](#m17-the-complete-search-schedule) | Short pooled runs and the separate-bank schedule |
| [M18](#m18-the-null-reference-with-hidden-copies)–[M24](#m24-the-clean-square-root-floor) | Purified and weighted progress under adaptive access |
| [M25](#m25-matching-bounds-for-an-arbitrary-partition)–[M30](#m30-the-complete-scientific-argument) | Fixed banks, tree cuts, matched cell sizes, calibration and circuit scope |

## Phase I Background and preliminaries

### M01 The search promise

**Central question.** What hidden input must the controller identify?

**Understanding target.** Describe the empty input and the single-mark inputs. Explain why a search output includes either a specific address or an absence symbol.

**Prerequisites.** None within this map.

**Conceptual connection.** The empty input serves both as a valid instance and as the lower bound's common reference.

**Canonical sources.** [Search model](../science/model.md) · [Childs §21.1](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=105).

### M02 Charged queries and free control

**Central question.** What is one call in this problem?

**Understanding target.** Identify the physical interface that applies the bit oracle and the subsequent noise. Count every call, including calls made to verify a candidate.

**Prerequisites.** [M01](#m01-the-search-promise).

**Conceptual connection.** Known controls, workspace, and the oracle implementation have distinct costs. The theorem compares algorithms at the same noisy interface.

**Canonical sources.** [Search model](../science/model.md) · [Childs §21.1](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=105) · [Layout and resource account](../science/layout-and-resources.md).

### M03 The reversible bit oracle

**Central question.** How can one query support both an ordinary bit test and coherent search?

**Understanding target.** Trace a query with its response in the computational basis. Extend the same reversible map to coherent superpositions of addresses and responses.

**Prerequisites.** [M01](#m01-the-search-promise), [M02](#m02-charged-queries-and-free-control).

**Conceptual connection.** This interface preserves a membership test on a definite address even when the reported bank is dephased.

**Canonical sources.** [Search model](../science/model.md) · [Childs §21.2](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=106).

### M04 Phase kickback and the marked projector

**Central question.** Which component acquires the unknown sign?

**Understanding target.** Diagonalize the response-bit flip on its plus and minus eigenspaces. Express the marked oracle as a reflection that acts only on the marked address with a minus response.

**Prerequisites.** [M03](#m03-the-reversible-bit-oracle).

**Conceptual connection.** Fixing the response to the minus eigenstate yields a Grover iterate. The full projector also covers arbitrary response states in the converse.

**Canonical sources.** [Childs bridge](CHILDS_BRIDGE.md) · [Progress proof](../science/lower-bound.md) · [Childs §21.2](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=106).

### M05 Uniform state and diffusion

**Central question.** Which known reflection makes the marked phase useful?

**Understanding target.** Construct a reflection about a uniform state over a supplied set from a preparation, a phase on the zero state, and the inverse preparation.

**Prerequisites.** [M02](#m02-charged-queries-and-free-control), [M04](#m04-phase-kickback-and-the-marked-projector).

**Conceptual connection.** The address set can be a bank or a union of banks. Its known preparation controls the cost outside query accounting.

**Canonical sources.** [Childs bridge](CHILDS_BRIDGE.md) · [Search algorithm](../science/upper-bound.md) · [Childs §19.1](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=95).

### M06 The Grover plane

**Central question.** How does repeating the pair of reflections amplify a mark?

**Understanding target.** Use the marked direction and its unmarked complement to obtain the two-dimensional angle update and its success probability after a fixed number of clean iterations.

**Prerequisites.** [M04](#m04-phase-kickback-and-the-marked-projector), [M05](#m05-uniform-state-and-diffusion).

**Conceptual connection.** One angle formula controls both a complete in-bank search and a short, low-success pooled trial.

**Canonical sources.** [Childs bridge](CHILDS_BRIDGE.md) · [Search algorithm](../science/upper-bound.md) · [Childs §19.1](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=95).

### M07 Verification and the absence output

**Central question.** Why does the search procedure test its sample?

**Understanding target.** Describe how a sampled basis address and a fresh response bit produce an exact test. Explain how absence is reported when no accepted candidate appears.

**Prerequisites.** [M01](#m01-the-search-promise), [M03](#m03-the-reversible-bit-oracle), [M06](#m06-the-grover-plane).

**Conceptual connection.** Exact verification gives the constructed algorithm zero false positives on the empty input.

**Canonical sources.** [Search model](../science/model.md) · [Search algorithm](../science/upper-bound.md).

### M08 The classical benchmark

**Central question.** Why does a classical controller still need linear query cost?

**Understanding target.** Compare a null run with a run whose mark is at an address the controller has never checked. Explain why noisy reports of a definite address give no additional input information.

**Prerequisites.** [M01](#m01-the-search-promise), [M02](#m02-charged-queries-and-free-control), [M03](#m03-the-reversible-bit-oracle).

**Conceptual connection.** The same promise and bit interface support a matched baseline for assessing the query advantage.

**Canonical sources.** [Childs §21.1](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=105) · [Layout and resource account](../science/layout-and-resources.md).

### M09 Address weights in the clean comparison

**Central question.** Why must a generic quantum query spread its ability to detect marks?

**Understanding target.** Express the per-mark exposure as the norm of its marked-query component. Use orthogonality of the address projectors to bound the sum of squared exposures.

**Prerequisites.** [M01](#m01-the-search-promise), [M04](#m04-phase-kickback-and-the-marked-projector).

**Conceptual connection.** A global progress bound can follow from small address weight without imposing a particular Grover circuit.

**Canonical sources.** [Progress proof](../science/lower-bound.md) · [Childs §23.1](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=117) · [Childs §23.3](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=121).

### M10 Bank projectors

**Central question.** What address information does a bank label keep?

**Understanding target.** Partition the basis into disjoint, known sets and associate an orthogonal projector with each set. Relate projector rank to bank size and note which operations preserve each bank subspace.

**Prerequisites.** [M02](#m02-charged-queries-and-free-control), [M03](#m03-the-reversible-bit-oracle).

**Conceptual connection.** A mark projector lies inside one bank projector. That containment couples the clean query displacement to the bank noise.

**Canonical sources.** [Search model](../science/model.md) · [Progress proof](../science/lower-bound.md).

### M11 Bank dephasing as a channel

**Central question.** Which matrix elements survive a bank measurement?

**Understanding target.** Apply the channel to an address matrix block. Recognize that a measurement leaves diagonal bank blocks unchanged and removes off-diagonal blocks when its result is ignored.

**Prerequisites.** [M10](#m10-bank-projectors).

**Conceptual connection.** States contained in a bank remain coherent. A superposition across banks may lose the interference required by a pooled Grover run.

**Canonical sources.** [Search model](../science/model.md) · [Childs bridge](CHILDS_BRIDGE.md).

### M12 Recorded noise and the full search model

**Central question.** When does an adaptive algorithm receive information about the noise?

**Understanding target.** Place the independent event draw and bank measurement immediately after the bit oracle. Distinguish the oracle's hidden input from the classical event flag and bank outcome that may be revealed to the controller.

**Prerequisites.** [M01](#m01-the-search-promise), [M02](#m02-charged-queries-and-free-control), [M07](#m07-verification-and-the-absence-output), [M09](#m09-address-weights-in-the-clean-comparison), [M11](#m11-bank-dephasing-as-a-channel).

**Conceptual connection.** For an independent tree cut the record can include the partition and the occupied cell. The output-record convention connects a construction that uses no records to a converse that admits the full classical record. In the renewal extension, initial age and event flags form an exogenous record, and bank outcomes form a separate input-dependent record.

**Canonical sources.** [Search model](../science/model.md) · [Progress proof](../science/lower-bound.md).

## Phase II Narrative and innovation

### M13 The event-free part of a pooled run

**Central question.** How can a short Grover run guarantee some success when the noise record is hidden?

**Understanding target.** Condition analytically on the event-free component of a fixed short run and multiply its probability by its clean search success probability.

**Prerequisites.** [M06](#m06-the-grover-plane), [M11](#m11-bank-dephasing-as-a-channel), [M12](#m12-recorded-noise-and-the-full-search-model).

**Conceptual connection.** All noise histories contribute nonnegative probabilities, so analyzing one component gives an achievable lower bound on a real trial's success.

**Canonical sources.** [Childs bridge](CHILDS_BRIDGE.md) · [Search algorithm](../science/upper-bound.md).

### M14 Verification and fresh restarts

**Central question.** How does modest success per run translate into bounded error?

**Understanding target.** Combine a candidate test with independent fresh attempts. Account for both the Grover iterations and one verification call per attempt within a fixed worst-case budget.

**Prerequisites.** [M07](#m07-verification-and-the-absence-output), [M13](#m13-the-event-free-part-of-a-pooled-run).

**Conceptual connection.** The useful run scale is limited by both the Grover angle and the probability of an event. Verification makes stopping early safe.

**Canonical sources.** [Search algorithm](../science/upper-bound.md).

### M15 Coherent search inside a bank

**Central question.** Why is a large fixed bank worth searching individually?

**Understanding target.** Keep the query state and diffuser supported on a single bank. Explain why every pinching event acts trivially during this run, including when the event probability equals one.

**Prerequisites.** [M05](#m05-uniform-state-and-diffusion), [M06](#m06-the-grover-plane), [M10](#m10-bank-projectors), [M12](#m12-recorded-noise-and-the-full-search-model).

**Conceptual connection.** A large bank can pay its clean square-root search cost without paying for coherence between banks.

**Canonical sources.** [Childs bridge](CHILDS_BRIDGE.md) · [Search algorithm](../science/upper-bound.md).

### M16 The threshold for pooling

**Central question.** Where does the size cutoff come from?

**Understanding target.** Compare the per-bank expression for restart exposure with the clean within-bank square-root cost. Derive the cutoff size at which the two terms agree.

**Prerequisites.** [M14](#m14-verification-and-fresh-restarts), [M15](#m15-coherent-search-inside-a-bank).

**Conceptual connection.** Pooling the short-run banks charges one shared square-root term while the noise contribution adds across their addresses.

**Canonical sources.** [Search algorithm](../science/upper-bound.md) · [Layout and resource account](../science/layout-and-resources.md).

### M17 The complete search schedule

**Central question.** How can the pooled run and separate searches share one error guarantee?

**Understanding target.** Describe the order of the pooled stage, the bank-by-bank stage, and the verification calls. Account for the empty input and for the unique stage that can contain the mark.

**Prerequisites.** [M07](#m07-verification-and-the-absence-output), [M14](#m14-verification-and-fresh-restarts), [M15](#m15-coherent-search-inside-a-bank), [M16](#m16-the-threshold-for-pooling).

**Conceptual connection.** Independence across attempts supplies amplification without an error budget that grows with the number of banks.

**Canonical sources.** [Search algorithm](../science/upper-bound.md).

### M18 The null reference with hidden copies

**Central question.** How can a proof represent noisy runs and adaptive controls in one space?

**Understanding target.** Purify the controller and store an inaccessible copy of each oracle event and bank outcome. Keep these history labels orthogonal while allowing the controller to use its own copy.

**Prerequisites.** [M09](#m09-address-weights-in-the-clean-comparison), [M12](#m12-recorded-noise-and-the-full-search-model).

**Conceptual connection.** The constructed history leaves the controller's actual statistics unchanged and provides branchwise control for the progress argument.

**Canonical sources.** [Progress proof](../science/lower-bound.md).

### M19 Damping histories for the marked bank

**Central question.** What changes when the analyst attenuates selected marked histories?

**Understanding target.** Apply one fixed amplitude factor each time the record reports the bank containing the hypothetical mark. Define squared distance to the exact null purification.

**Prerequisites.** [M10](#m10-bank-projectors), [M18](#m18-the-null-reference-with-hidden-copies).

**Conceptual connection.** Bank-specific damping is an analysis device that retains the noise branches needed to absorb the marked-query cross term. With renewal timing the damping factor can depend on the current age, which the prefix of clock outcomes determines.

**Canonical sources.** [Progress proof](../science/lower-bound.md).

### M20 Observed outputs under damping

**Central question.** How does bounded error force a constant terminal distance?

**Understanding target.** Project both purifications onto the reported absence outcome. The projected null norm is at least $`\sqrt{1-\epsilon}`$, and the projected damped marked norm is at most $`\sqrt\epsilon`$. Use their difference to bound the full distance.

**Prerequisites.** [M01](#m01-the-search-promise), [M18](#m18-the-null-reference-with-hidden-copies), [M19](#m19-damping-histories-for-the-marked-bank).

**Conceptual connection.** Bounded error gives the terminal probability separation. Orthogonal inaccessible histories ensure that damping can only reduce the marked weight on the reported absence outcome.

**Canonical sources.** [Progress proof](../science/lower-bound.md).

### M21 The query contribution to one-step progress

**Central question.** What can the clean bit operation do before the measurement?

**Understanding target.** Expand the change in squared distance under the marked reflection. Bound its cross term using the marked query component of the null state and the marked bank component of the state discrepancy.

**Prerequisites.** [M04](#m04-phase-kickback-and-the-marked-projector), [M09](#m09-address-weights-in-the-clean-comparison), [M10](#m10-bank-projectors), [M19](#m19-damping-histories-for-the-marked-bank).

**Conceptual connection.** The projectors that define the oracle and noise act on nested address subspaces, giving the bank discrepancy the role it needs in the next step.

**Canonical sources.** [Progress proof](../science/lower-bound.md).

### M22 A negative term from the measured branch

**Central question.** How does the noisy branch limit the clean contribution?

**Understanding target.** Expand the squared discrepancy after damping in the measured marked-bank branch. Obtain a negative term in the bank discrepancy and a positive cost from the null bank amplitude.

**Prerequisites.** [M11](#m11-bank-dephasing-as-a-channel), [M19](#m19-damping-histories-for-the-marked-bank), [M21](#m21-the-query-contribution-to-one-step-progress).

**Conceptual connection.** Multiplying by the event probability lets the negative term absorb the clean cross term even when the controller receives the branch label.

**Canonical sources.** [Progress proof](../science/lower-bound.md).

### M23 Weighted progress across all banks

**Central question.** How can one potential cover all possible marks?

**Understanding target.** Choose the damping strength and the corresponding potential weight separately for each bank. Use the orthogonality of the bank projectors to bound weighted progress per physical call.

**Prerequisites.** [M09](#m09-address-weights-in-the-clean-comparison), [M10](#m10-bank-projectors), [M20](#m20-observed-outputs-under-damping), [M22](#m22-a-negative-term-from-the-measured-branch).

**Conceptual connection.** The bank-size dependence comes from balancing sensitivity to the marked address against the cost of changing its entire bank history. For the renewal theorem, average this per-call bound using the stationary age law and compare it with the clean bound at low-risk ages. [Renewal bank proof](../science/renewal-bank-search.md#adaptive-lower-bound)

**Canonical sources.** [Progress proof](../science/lower-bound.md).

### M24 The clean square-root floor

**Central question.** Why does the final lower bound retain a square-root term?

**Understanding target.** Compare undamped null and marked evolutions under the same measurement isometry. Use the per-query norm increment and the terminal probability separation to recover the clean square-root obstruction.

**Prerequisites.** [M07](#m07-verification-and-the-absence-output), [M09](#m09-address-weights-in-the-clean-comparison), [M18](#m18-the-null-reference-with-hidden-copies), [M20](#m20-observed-outputs-under-damping), [M21](#m21-the-query-contribution-to-one-step-progress).

**Conceptual connection.** This bound holds even when the weighted bank contribution is small or the event probability vanishes.

**Canonical sources.** [Progress proof](../science/lower-bound.md) · [Childs §23.1](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=117) · [Childs §23.3](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=121).

### M25 Matching bounds for an arbitrary partition

**Central question.** How do the two lower bounds meet the algorithm's cost?

**Understanding target.** Combine the weighted and clean obstructions, then charge the pooled preparation trials, independent bank searches, and verification calls. Recover the cost law and its constants' scope.

**Prerequisites.** [M17](#m17-the-complete-search-schedule), [M20](#m20-observed-outputs-under-damping), [M23](#m23-weighted-progress-across-all-banks), [M24](#m24-the-clean-square-root-floor).

**Conceptual connection.** The upper bound uses no record and the lower bound permits full records. This shows the same query order at either end of that access range.

**Canonical sources.** [Search model](../science/model.md) · [Search algorithm](../science/upper-bound.md) · [Progress proof](../science/lower-bound.md).

### M26 Reading the limiting cases

**Central question.** How does the law behave for a single bank, singleton banks, or equal banks?

**Understanding target.** Evaluate the formula for one bank and for full address dephasing. Then express fixed banks as a random choice of the root cut or the bank cut. For a node $`B`$ identify its split probability and minimize the larger of that probability and $`1/\sqrt{|B|}`$ along a leaf's path.

**Prerequisites.** [M08](#m08-the-classical-benchmark), [M16](#m16-the-threshold-for-pooling), [M25](#m25-matching-bounds-for-an-arbitrary-partition).

**Conceptual connection.** The cost of a leaf in a fixed layout becomes a choice between the whole address space and a protected bank. [Moving measurement example](CHILDS_BRIDGE.md#when-the-measured-block-moves)

**Canonical sources.** [Search model](../science/model.md) · [Tree law](../science/hierarchical-search.md#model-and-cost-law) · [Layout and resource account](../science/layout-and-resources.md).

### M27 Fidelity of the address channel

**Central question.** What property of the bank layout does an averaged calibration record?

**Understanding target.** Express entanglement fidelity using the squared bank ranks. Relate it to average gate fidelity of the address channel with the record discarded. Recover the probability of separating a pair of addresses by preparing the response in the plus state and measuring interference.

**Prerequisites.** [M10](#m10-bank-projectors), [M11](#m11-bank-dephasing-as-a-channel).

**Conceptual connection.** The second moment loses the identities of coherent pairs. Sorting the measured deficits in a row recovers the corresponding leaf cost for a tree.

**Canonical sources.** [Layout and resource account](../science/layout-and-resources.md) · [Two-address calibration](../science/calibration.md#calibration-with-two-addresses).

### M28 Equal fidelity and different search exponents

**Central question.** How can two calibrated layouts have sharply different costs?

**Understanding target.** Check the squared-rank sum for the two fixed layouts. Then keep the entire cell-size list fixed while the selected block moves in the prefix tree. Evaluate the two sums of leaf costs and derive the $`N^{1/4}`$ upper bound on how fast their ratio can grow.

**Prerequisites.** [M25](#m25-matching-bounds-for-an-arbitrary-partition), [M26](#m26-reading-the-limiting-cases), [M27](#m27-fidelity-of-the-address-channel).

**Conceptual connection.** The proof uses the probability mass of the finest outcomes. Deficits for a random balanced split show exactly where the size argument needs the common tree.

**Canonical sources.** [Layout and resource account](../science/layout-and-resources.md) · [Maximal separation](../science/calibration.md) · [Crossing partitions](../science/calibration.md#where-the-tree-matters).

### M29 Circuit overhead and access assumptions

**Central question.** What hardware resources sit outside the query count?

**Understanding target.** Describe a circuit for the known preparation and diffusion in a structured partition. For a tree, group addresses of comparable cost inside a node that rarely splits. Sum the overhead for small groups across scales. Identify the state preparations and layout data required outside the oracle.

**Prerequisites.** [M02](#m02-charged-queries-and-free-control), [M05](#m05-uniform-state-and-diffusion), [M17](#m17-the-complete-search-schedule), [M25](#m25-matching-bounds-for-an-arbitrary-partition).

**Conceptual connection.** An oracle-query advantage becomes a runtime comparison only after the known controls, oracle interface, and baseline costs are matched.

**Canonical sources.** [Search algorithm](../science/upper-bound.md) · [Tree schedule](../science/hierarchical-search.md#search-schedule) · [Layout and resource account](../science/layout-and-resources.md).

### M30 The complete scientific argument

**Application.** Write the attenuated Grover vector before normalization. Compute the expected empty-bank cost including the last verification query. [Check the argument](../science/filtered-search.md).

**Central question.** Which features of the interface determine the search budget?

**Understanding target.** Allocate attenuation to the finest outcomes until their total mass reaches $`t_i`$. Show that all leaves sharing an attenuated cell have equal cost. Use the response signs to bound weighted progress by five per call, then match the tree schedule. State which records arrive and when.

**Prerequisites.** [M12](#m12-recorded-noise-and-the-full-search-model), [M17](#m17-the-complete-search-schedule), [M25](#m25-matching-bounds-for-an-arbitrary-partition), [M26](#m26-reading-the-limiting-cases), [M28](#m28-equal-fidelity-and-different-search-exponents), [M29](#m29-circuit-overhead-and-access-assumptions).

**Conceptual connection.** The partition identifies which coherence survives, the rate identifies how long to rely on coherence between banks, and the lower bound certifies the combined cost. Reconstruct how the stationary clock and bank sizes set the pooling threshold in the renewal extension. [Optimal pooling threshold](../science/renewal-bank-search.md#threshold-for-arbitrary-partitions-under-the-same-clock)

**Canonical sources.** [Search model](../science/model.md) · [Search algorithm](../science/upper-bound.md) · [Progress proof](../science/lower-bound.md) · [Layout and resource account](../science/layout-and-resources.md) · [Tree converse](../science/hierarchical-search.md#adaptive-converse) · [Childs bridge](CHILDS_BRIDGE.md).
