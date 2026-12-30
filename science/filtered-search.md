# Filtering a bank before paying for more queries

Keep the [fixed-bank XOR model](model.md) at measurement probability one with equal bank size b. For a rare target the cost of a trial on an **empty bank** is decisive. A two-outcome test on the uniform direction improves the leading success per expected empty call.

Write s for the uniform vector of the chosen bank. After t Grover calls, apply a known unitary taking s to the first basis vector. Rotate a flag conditional on that vector so it continues with amplitude a. Undo the basis change and measure the flag. Only the continuing branch, with operator $`I-(1-a)|s\rangle\langle s|`$, receives r more Grover calls and a final charged XOR verification. Every oracle call stays inside the bank. No knowledge of the mark or of a redraw is used.

Put $`\theta=\arcsin(1/\sqrt b)`$. For one static marked item in this bank the unconditional hit probability is exactly

```math
\left[a\cos(2t\theta)\sin((2r+1)\theta)
+\sin(2t\theta)\cos((2r+1)\theta)\right]^2 .
```

Indeed, in the Grover plane starting from s the orthogonal component after t steps is $`\sin(2t\theta)`$ and survives the filter unchanged. The final marked projection adds the last angle $`\theta`$. If the bank is empty all amplitude lies on s, so the expected cost is $`t+a^2(r+1)`$. This distinction would vanish if the test discarded the continuing state.

For $`t=\lfloor\sqrt b/2\rfloor`$, $`r=\lfloor\sqrt b/10\rfloor`$ and $`a=5/8`$, the ratio of hit probability to expected empty cost, multiplied by $`\sqrt b`$, tends to 1.4753063. Independent fixed-length Grover restarts achieve at most 1.44923 in this limit. This comparison leaves the [bounded-error order theorem](lower-bound.md) intact.

For a mark redrawn each boundary with probability p, sample banks uniformly with replacement and keep the latest verified address. When $`p\sqrt b\to0`$ and $`p\sqrt N\to\infty`$, the typical segment accommodates many trials yet rarely selects the correct bank. Up to the first such choice, its behavior follows the null durations exactly. The expected number of opportunities is asymptotic to the mean age divided by the expected empty cost. Multiplying by the chance $`b/N`$ of choosing the right bank and the static hit probability gives the improved lower bound at a surprise readout. The companion proof controls interrupted trials, missed starts and the separate schedule-informed converse.

[Overview](../README.md)

[Companion analysis in Moving-Target-Quantum-Search](https://github.com/GoGoKo699/Moving-Target-Quantum-Search/blob/3945bb529eadce957c756fdd826d8478e3aa3af1/science/filtered-search.md). Average the number of full null trials over the geometric age. Bound the contribution lost by ignoring the interrupted trial.
