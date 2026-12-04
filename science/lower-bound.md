# Adaptive lower bound

The lower bound applies even when the algorithm sees the flag and the measured bank after every call. Fix a worst-case $`T`$-query algorithm. If necessary, pad branches that halt early with dummy queries and protect the output in a separate register. Purify all inter-query operations with input-independent isometries and retain an inaccessible copy of every classical oracle measurement record. The controller may still use the original records.

Write $`A`$ for the unit-norm null-input purification immediately before a query. For a mark at $`i\in B_b`$, write $`\Phi_i`$ for a modified marked-input purification. Weight each branch of its inaccessible history by $`(1-\lambda_b)^{h_b}`$, where $`h_b`$ counts measurements of bank $`b`$ so far and $`0\lt\lambda_b\le1`$. The weighting acts only on the inaccessible copy. The observable state of $`\Phi_i`$ is subnormalized and bounded in positive-semidefinite order by the actual observable marked-input state. Indeed, tracing out the history kills cross terms between distinct records, leaving each actual positive conditional state multiplied by a factor in $`[0,1]`$.

Use the squared progress $`H_i=\|A-\Phi_i\|^2`$. It starts at zero. At the end, project the purification onto the reported answer `none`. The projected null norm is at least $`\sqrt{1-\epsilon}`$ and the projected subnormalized marked norm is at most $`\sqrt\epsilon`$. Consequently

```math
H_i(T)\ \ge\ \left(\sqrt{1-\epsilon}-\sqrt\epsilon\right)^2
```

for every possible mark.

## One-call inequality

Let $`Q_i`$ project onto address $`i`$ and target state $`|-\rangle`$, leaving the rest arbitrary. The marked XOR is the reflection $`U_i=I-2Q_i`$. Set $`E=U_i\Phi_i-A`$. The clean-oracle change in progress equals

```math
\|E\|^2-H_i
  = -4\|Q_i A\|^2-4\operatorname{Re}\langle Q_i A,Q_i E\rangle
  \le 4\|Q_i A\|\|P_b E\|.
```

The undamped noise isometry places the no-measurement vector and each projected bank vector into separate histories with amplitudes $`\sqrt{1-p}`$ and $`\sqrt p`$. Applying this common isometry preserves $`\|E\|^2`$. The damping modifies only the just-measured-$`b`$ component, replacing $`P_b E`$ in that component by $`(1-\lambda_b)P_b E-\lambda_b P_b A`$. If $`e=\|P_b E\|`$ and $`g=\|P_b A\|`$, the change in squared norm before the factor $`p`$ is bounded by

```math
-(2\lambda_b-\lambda_b^2)e^2
  +2\lambda_b(1-\lambda_b)eg+\lambda_b^2 g^2
  \ \le\ -\frac{\lambda_b}{2} e^2+3\lambda_b g^2.
```

Combine these inequalities and maximize the resulting quadratic in $`e`$. For $`p\gt0`$ this gives

```math
\Delta H_i
  \ \le\ \frac{8\|Q_i A\|^2}{p\lambda_b}
        + 3p\lambda_b\|P_b A\|^2.
```

Later common isometries leave the potential unchanged. Thus the bound applies to a call embedded in an arbitrary adaptive protocol.

## Weight the possible marks

For $`p\gt0`$, take $`\lambda_b=\min\{1,(p\sqrt{d_b})^{-1}\}`$ and weight each $`H_i`$ for $`i\in B_b`$ by $`w_i=p\lambda_b`$. The positive term proportional to $`\|Q_i A\|^2`$ then sums to at most eight by orthogonality. The bank terms sum to at most three because $`d_b(p\lambda_b)^2\le1`$ and $`\sum_b\|P_b A\|^2=1`$. The weighted progress grows by at most eleven per call, while its final value is at least

```math
\left(\sqrt{1-\epsilon}-\sqrt\epsilon\right)^2
  \sum_b d_b p\lambda_b
 = \left(\sqrt{1-\epsilon}-\sqrt\epsilon\right)^2
  \sum_b\min\{p\,d_b,\sqrt{d_b}\}.
```

This yields the partition-dependent lower bound. The same purification with no damping also gives the usual clean hybrid lower bound. The distance for mark $`i`$ can grow by at most $`2\|Q_i A\|`$ in one call by the triangle inequality, since the noise is a common isometry. Averaging this quantity over addresses gives at most $`2/\sqrt N`$ by Cauchy–Schwarz. The final distance is at least $`\sqrt{1-\epsilon}-\sqrt\epsilon`$ for every mark. Hence $`T=\Omega_\epsilon(\sqrt N)`$ for all $`p`$, including $`p=0`$. Combining the two bounds proves the claim.

The derivation uses classical post-call records and an inaccessible history, as specified by the [oracle model](model.md). A coherent copy of the measurement environment or an advance flag changes that interface.

[Oracle model](model.md) · [Search algorithm](upper-bound.md) · [Layout examples](layout-and-resources.md)
