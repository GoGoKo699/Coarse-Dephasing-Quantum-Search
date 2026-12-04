# Optimal search with renewal bank measurements

Let $`M=\Theta(N^{9/10})`$ addresses lie in banks of size $`\Theta(N^{1/5})`$. The remaining addresses lie in banks of size $`\Theta(N^{3/4})`$. With stationary alternating renewal noise at $`\alpha=3`$, $`\beta=4`$, the bounded-error query complexity for finding the unique marked address is $`\Theta(N^{27/40})`$. The upper bound uses the clock flags and protected memory. The lower bound allows arbitrary feedback from the revealed bank outcomes and arbitrary protected memory.

[Science guide](README.md) · [Quantum-Search-Noise-Clocks](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/main/science/renewal-bank-search.md)

## Oracle and clock

Let $`B_b`$ be the known address banks and $`P_b`$ their projectors on the exposed address register. Each physical call first applies the ordinary XOR oracle. If the exogenous clock bit $`Z_t=1`$, it then measures $`\{P_b\}_b`$ and returns the classical bank label $`Y_t=b`$ after the call. If $`Z_t=0`$, the address is untouched after the XOR and $`Y_t=\bot`$. There is no operation between XOR and measurement. All calls advance the clock, including parked calls and verification calls.

Fix $`0\lt c_L\lt1/2`$. At pre-call age $`a`$, the hazard is

```math
h(a)=\begin{cases}
c_L(a+2)^{-4},&a\ \text{even},\\
\min\{1/2,6/(a+2)\},&a\ \text{odd}.
\end{cases}
```

Write $`S(\ell)=\Pr(L\ge\ell)=\prod_{a=0}^{\ell-2}(1-h(a))`$ and $`\mu=\mathbb E L`$. The even hazards are summable. The sum of the odd hazards through age $`m`$ is $`3\log m+O(1)`$ and their squares are summable. Hence $`S(\ell)=\Theta(\ell^{-3})`$ and $`\mu\lt\infty`$. The algorithm receives $`A_1`$ drawn from $`\pi(a)=S(a+1)/\mu`$. The clock updates as $`A_{t+1}=0`$ after an event and $`A_{t+1}=A_t+1`$ otherwise. This initialization makes $`A_t\sim\pi`$ at every deterministic call index. The clock law is independent of the input and controller. The observed bank labels can depend on the input and controller.

## Upper bound

Search the $`M`$ small-bank addresses together using $`K=\Theta(\sqrt M)`$ rounded Grover iterations. Set a threshold $`u=\Theta(K^{1/4})`$ high enough that $`h(a)\le \eta/K`$ at all even ages $`a\ge u`$, for a fixed error allowance $`\eta\gt0`$. Expose the logical address only at such ages. Park it in protected memory on all other calls and issue XOR queries at a fixed basis address with response $`|+\rangle`$. Both XOR and bank measurement leave that dummy query state unchanged. After an active call, apply Grover diffusion and save the logical register again. The chance of any event on the first $`K`$ active calls is at most $`\eta`$ by a union bound on conditional hazards. Verification of the measured candidate takes one basis-state XOR call and is exact.

In the initial partial cycle, either an event occurs within $`u+2K+2`$ calls or $`K`$ active slots have already elapsed. From the first event onward, a fresh cycle of length at least $`2u+2`$ supplies at least $`u/2`$ active slots in $`[u,2u]`$ and has probability $`q=\Theta(u^{-3})`$. Let $`J_K`$ be the number of fresh cycles inspected to obtain $`\lceil 2K/u\rceil`$ productive cycles. Its mean is $`\lceil 2K/u\rceil/q`$. The event $`J_K\ge j`$ depends only on cycles before $`j`$, so the expected charged duration $`\mathbb E\sum_{j=1}^{J_K}L_j`$ is $`\mu\mathbb E J_K`$. A deterministic cap of $`\lceil\mu\mathbb E J_K/\eta\rceil`$ on this fresh-cycle stage bounds timeout by $`\eta`$. The rounded Grover run misses with probability at most $`1/M`$ when it completes without any active event. Choosing $`\eta`$ below half the target error gives bounded error for sufficiently large $`M`$. A fixed bounded number of basis calls handles smaller pools. The full pool cost, including parked calls, initialization and verification, is

```math
O(Ku^2+u^3)=O(M^{3/4})=O(N^{27/40}).
```

If the pool returns no verified candidate, search the large banks one at a time. Within a bank, every bank projector acts as either identity or zero, so the event leaves the within-bank Grover state intact. The number of large banks is $`\Theta(N^{1/4})`$. Their total cost is $`O(N^{1/4}N^{3/8})=O(N^{5/8})`$, including per-bank verification. Verification rules out a false positive in every empty bank, so the fixed per-search error only matters in the bank that actually contains the mark. The pool and large-bank costs sum to $`O(N^{27/40})`$.

## Adaptive lower bound

The following bound holds for every subset $`\mathcal D`$ of $`M`$ candidate addresses with at most $`d`$ of them in any one bank. Let $`T`$ be a deterministic call cap and fix error $`\epsilon\lt1/2`$. Then

```math
T+1=\Omega_\epsilon\left(\frac{M}{\sqrt d+\mathbb E_{A\sim\pi}[\min\{\sqrt M,h(A)^{-1}\}]}\right).
```

Append an exact basis-state verification query and pad halted branches with parked calls, preserving the output. This extends any algorithm for the unique-mark promise to a comparison against the all-zero oracle. The all-zero run now always reports failure. In the analysis of call $`t`$, condition only on the exogenous prefix $`(A_1,Z_1,\ldots,Z_{t-1})`$. Keep the classical bank record in the controller and an inaccessible orthogonal copy in the purification. Purify the controller's own operations too. Then the conditional next-event probability is $`p=h(A_t)`$, the same for all input oracles. For a given exogenous prefix, the null state $`v_0`$ has norm one. For every marked address $`i\in\mathcal D`$, retain a modified marked state $`v_i`$, initially identical to $`v_0`$. At every event that reports the bank containing $`i`$, multiply the corresponding inaccessible-history component of $`v_i`$ by $`1-\lambda`$, for a predictable $`0\le\lambda\le1`$ specified below. Tracing out the inaccessible copies makes the modified observable state a positive-operator lower bound on the actual marked state, since each classical history is weighted by a number in $`[0,1]`$. In particular $`\|v_i\|\le1`$. The physical algorithm is the same on all histories.

Let $`H_i=\|v_0-v_i\|^2`$. The marked XOR is $`U_i=I-2Q_i`$, where $`Q_i`$ projects onto address $`i`$ and response $`|-\rangle`$. Write $`E_i=U_i v_i-v_0`$, $`a_i=\|Q_i v_0\|`$, $`e_i=\|P_{b(i)}E_i\|`$, and $`g_b=\|P_bv_0\|`$. The change before the bank measurement is

```math
\begin{aligned}
\|E_i\|^2-H_i
&=-4a_i^2-4\operatorname{Re}\langle Q_i v_0,Q_i E_i\rangle\\
&\le4a_i e_i.
\end{aligned}
```

The undamped event isometry preserves squared norm on the direct sum over banks. On its $`b(i)`$ component the damping replaces $`P_{b(i)}E_i`$ by $`(1-\lambda)P_{b(i)}E_i-\lambda P_{b(i)}v_0`$. Expand the squared norm of this component. The change on the event branch is at most

```math
\begin{aligned}
&(-2\lambda+\lambda^2)e_i^2 + \lambda^2 g_{b(i)}^2\\
&\quad +2\lambda(1-\lambda)e_i g_{b(i)}\\
&\le -\frac{\lambda}{2}e_i^2+3\lambda g_{b(i)}^2.
\end{aligned}
```

Here the mixed term uses $`2e_i g_{b(i)}\le e_i^2/2+2g_{b(i)}^2`$. The event branch occurs with probability $`p`$. With $`k=p\lambda\gt0`$, completing the square gives

```math
\mathbb E[\Delta H_i\mid A_1,Z_{\lt t}]
\le \frac{8a_i^2}{k}+3k g_{b(i)}^2.
```

If $`p\ge M^{-1/2}`$, use $`\lambda=\min\{1,1/(p\sqrt d)\}`$, so $`1/k=\max\{1/p,\sqrt d\}`$. Orthogonality gives $`\sum_{i\in\mathcal D}a_i^2\le1`$ and $`\sum_{i\in\mathcal D}g_{b(i)}^2\le d`$. Summing gives drift at most $`11\max\{1/p,\sqrt d\}`$. If $`p\lt M^{-1/2}`$, use zero damping on this call. Since $`e_i\le2`$, clean drift summed over $`\mathcal D`$ is at most $`8\sqrt M`$ by Cauchy–Schwarz. Thus the conditional drift of $`\sum_{i\in\mathcal D}H_i`$ is at most $`11(\sqrt d+\min\{\sqrt M,1/p\})`$ in both cases. All controller isometries preserve progress. Bank outcomes stay in their own registers in this argument, while averaging over the exogenous prefixes brings in the stationary age distribution.

For the terminal step, form the direct sum over full exogenous transcripts, with the same square-root probability weights for every input. Projection onto the failure output has null norm one and modified marked norm at most $`\sqrt\epsilon`$. The reverse triangle inequality gives unconditional terminal progress at least $`(1-\sqrt\epsilon)^2`$ for each $`i\in\mathcal D`$. This uses overall success averaged over the clock. The drift estimate and the initially zero progress prove the subset bound.

For the specified hazard, put $`v=M^{1/8}`$. Up to constants the even-age contribution is

```math
\sum_{\substack{a\le v\\a\text{ even}}}(a+1)
+\sqrt M\sum_{\substack{a\gt v\\a\text{ even}}}(a+1)^{-3}
=\Theta(M^{1/4}).
```

The odd-age contribution is $`O(1)`$ since $`h(a)^{-1}=O(a+1)`$. Apply the subset bound to the small-bank pool, where $`d=O(N^{1/5})`$ and $`\sqrt d=O(N^{1/10})=o(M^{1/4})`$. This gives $`\Omega(M^{3/4})=\Omega(N^{27/40})`$. If the resource is worst-case *expected* charged calls, truncate at a sufficiently large fixed multiple of that expectation. Markov's inequality raises the fixed error by arbitrarily little, so the same lower exponent applies.

## Threshold for arbitrary partitions under the same clock

The drift calculation also gives a threshold rule for any known partition with sizes $`d_b`$. Let $`D`$ be the unique real solution in $`[1,N]`$ to $`\sum_b\min(d_b/D,1)=D`$. Write $`M_0=\sum_{d_b\le D}d_b`$ and $`J=\#\{b:d_b\gt D\}`$, so $`M_0+DJ=D^2`$. Pool the banks of size at most $`D`$ and search each larger bank separately. The optimal bounded-error cost has order

```math
\frac{M_0}{\sqrt D}+\sum_{d_b\gt D}\sqrt{d_b}.
```

To show the converse, weight each $`H_i`$ by $`w_b=1/\sqrt{\max(D,d_b)}`$ for $`i\in B_b`$. Use $`\lambda_b=\min\{1,1/(p\sqrt{d_b})\}`$ on bank $`b`$ and let $`Y=(\sum_b d_bw_b^2)^{1/2}=\sqrt D`$. Then $`w_b\sqrt{d_b}\le1`$ and $`w_b\le D^{-1/2}`$. The sum of the positive bank terms in the one-call bound is at most $`3`$, since $`d_b p\lambda_b w_b\le1`$. Before damping the weighted clean drift is at most $`8Y`$. After completing the square the weighted drift is at most $`8\max\{1,1/(p\sqrt D)\}+3`$. Taking the smaller of the two bounds, with the positive bank term included in both, gives at most $`11+(8/\sqrt D)\min\{D,1/p\}`$. Its stationary mean is $`O(1)`$ by the same age calculation with cutoff at order $`D^{1/4}`$. The terminal weighted progress is of order $`\sum_b d_bw_b`$, which gives the claimed converse.

The pooled part of the strategy costs $`O(M_0^{3/4})`$. If $`M_0\ge D^2/2`$, its cost is $`O(M_0/\sqrt D)`$. If $`M_0\lt D^2/2`$, then $`J\gt D/2`$ and the large-bank cost term is at least $`D^{3/2}/2`$, which already covers the pooled cost. Both cases attain the converse within a constant factor.

## Source and scope

The branch-damping step comes from the coarse-dephasing adaptive converse. The alternating clock and protected-register policy come from the predictable-query theorem. The joint step conditions on the clock while damping only branches with the measured bank containing the candidate mark. [Coarse-dephasing converse](lower-bound.md) · [Predictable queries](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/main/science/predictable-queries.md)

Agarwal, Rao and Song's time-varying dephasing model gives related full-index bounds. The common educational source is Andrew M. Childs's *Lecture Notes on Quantum Algorithms*, 17 April 2025, §§19.1–19.3 for Grover search and amplitude amplification and §23 for query adversaries. [Time-varying dephasing](https://arxiv.org/html/2610.00506v2) · [Childs lecture notes](https://www.cs.umd.edu/~amchilds/qa/qa.pdf)

The finite verifier checks the recorded-channel drift, stationary age calculation, and partition threshold. The asymptotic estimates follow from the proof above. [Finite verifier](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/main/verification/check_renewal_bank_search.py)
