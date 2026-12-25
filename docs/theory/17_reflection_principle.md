## 1. Concept and context

Section 5.3 gives a second proof of Theorem 5.2.5 (the distribution of the first passage time $`\tau_1`$, established via moment-generating functions in the previous card), based on the reflection principle. As in Section 5.2, it first considers a symmetric random walk, obtaining formula (5.2.22); the remainder of the argument to obtain Theorem 5.2.5 is the same as in Section 5.2. The reflection principle provides a geometric path-counting argument instead: every path that reaches level 1 by a given time but ends below it corresponds to a "reflected" path that ends above level 1. The book notes that this same reflection idea will be reused later in the study of Brownian motion (Section 5.3, p. 127).

## 2. Formal definitions

* **Reflected path**: for a path $`M_0,\dots,M_{2j-1}`$ that reaches level 1 at some first passage time $`\tau_1\le2j-1`$, the reflected path keeps the original path up to $`\tau_1`$ and from that moment on steps up each time the original path steps down and steps down each time the original path steps up (p. 127).
* **$`M_n^*`$**: the maximum-to-date process of a random walk $`M_k`$, $`M_n^*=\max_{1\le k\le n}M_k`$, introduced in Exercise 5.5 (Eq. 5.7.2, p. 140).

## 3. Key equations

Section 5.3 itself contains no equations numbered by the author: the whole section is a prose-and-diagram combinatorial argument that re-derives (5.2.22) from the previous card without assigning it a new number.

*Unnumbered formulas worked out in the text:* the path-partition identity (p. 127)

```math
\mathbb{P}\{\tau_1\le2j-1\} = \mathbb{P}\{M_{2j-1}=1\} + 2\,\mathbb{P}\{M_{2j-1}\ge3\} = 1-\mathbb{P}\{M_{2j-1}=-1\}
```

the path count (p. 128)

```math
\mathbb{P}\{M_{2j-1}=-1\} = \binom{2j-1}{j}\left(\frac12\right)^{2j-1} = \frac{(2j-1)!}{j!(j-1)!}\left(\frac12\right)^{2j-1}
```

and the resulting re-derivation of (5.2.22) (pp. 128–129),

```math
\mathbb{P}\{\tau_1=2j-1\} = \frac{(2j-2)!}{j!(j-1)!}\left(\frac12\right)^{2j-1}
```

*Equations numbered in the exercises (Section 5.7):* the book numbers them inside the exercise statements, where they are also quoted in Section 6 below.

```math
M_n^* = \max_{1\le k\le n} M_k \quad \text{(5.7.2)}
```

The formula that Exercise 5.5(i) asks the reader to show is (p. 140)

```math
\mathbb{P}\{M_n^*\ge m,\, M_n=b\} = \mathbb{P}\{M_n=2m-b\} = \frac{n!}{\left(\frac{n-b}{2}+m\right)!\left(\frac{n+b}{2}-m\right)!}\left(\frac12\right)^n
```

Part (ii) of the same exercise asks what this probability is when the random walk is asymmetric; the book gives no formula for it.

## 4. Assumptions and domain of validity

* Section 5.3 carries out the reflection argument for the symmetric random walk, obtaining formula (5.2.22); the remainder of the argument to obtain Theorem 5.2.5 for a walk with up-step probability $`p`$ is the same as in Section 5.2 (p. 127). In the path count, each path of $`2j-1`$ steps has probability $`\left(\frac12\right)^{2j-1}`$ (p. 128).
* Exercise 5.5 takes $`n`$ and $`m`$ to be even positive integers and $`b`$ to be an even integer less than or equal to $`m`$, and assumes $`m\le n`$ and $`2m-b\le n`$ (p. 140).

## 5. Theorems and proof outline

This section introduces no new numbered theorem. It gives a second proof of Theorem 5.2.5 (stated in the previous card), based on the reflection principle: the reflection argument is carried out for the symmetric random walk and yields (5.2.22), and the remainder of the argument to obtain Theorem 5.2.5 is the same as in Section 5.2 (p. 127).

*Proof outline:*

1. Fix $`2j-1`$ tosses. To count the paths that reach level 1 by time $`2j-1`$, one counts the paths that exceed 1 at time $`2j-1`$ ($`M_{2j-1}\ge3`$), the paths that are at 1 at time $`2j-1`$ ($`M_{2j-1}=1`$), and the paths that reached 1 at some time prior to $`2j-1`$ but are below 1 at time $`2j-1`$ ($`M_{2j-1}\le-1`$).
2. Reflecting a path after its first passage time $`\tau_1`$: if the original path ends above 1 at time $`2j-1`$, the reflected path ends below 1, and vice versa. The paths of the third family correspond to the reflected paths that exceed 1, and there are as many reflected paths that exceed 1 at time $`2j-1`$ as there are original paths that exceed 1 at time $`2j-1`$.
3. This gives $`\mathbb{P}\{\tau_1\le2j-1\}=\mathbb{P}\{M_{2j-1}=1\}+2\mathbb{P}\{M_{2j-1}\ge3\}`$; using symmetry ($`\mathbb{P}\{M_{2j-1}\ge3\}=\mathbb{P}\{M_{2j-1}\le-3\}`$), this simplifies to $`\mathbb{P}\{\tau_1\le2j-1\}=1-\mathbb{P}\{M_{2j-1}=-1\}`$.
4. Reaching $`M_{2j-1}=-1`$ requires exactly $`j-1`$ heads and $`j`$ tails in the first $`2j-1`$ tosses, so $`\mathbb{P}\{M_{2j-1}=-1\}=\binom{2j-1}{j}(1/2)^{2j-1}`$.
5. For $`j\ge2`$, differencing gives $`\mathbb{P}\{\tau_1=2j-1\}=\mathbb{P}\{\tau_1\le2j-1\}-\mathbb{P}\{\tau_1\le2j-3\}=\mathbb{P}\{M_{2j-3}=-1\}-\mathbb{P}\{M_{2j-1}=-1\}`$; substituting the binomial counts for $`2j-3`$ and $`2j-1`$ tosses and simplifying algebraically recovers (5.2.22) (pp. 128–129).
6. The book illustrates this with three tosses ($`j=2`$): among the 8 paths, 5 reach level 1 (HHH, HHT, HTH, HTT, THH). HTT reaches 1 at step 1 and ends at $`-1`$; reflecting its remaining steps (T,T $`\to`$ H,H) gives exactly HHH, the one original path ending above 1 (p. 127; Figure 5.3.1, p. 128).

## 6. Exercises in this section

* **Exercise 5.4 (Distribution of $`\tau_2`$), part (ii) (pp. 139–140):** Consider the symmetric random walk, and let $`\tau_2`$ be the first time the random walk, starting from level 0, reaches the level 2. (Part (i), which uses the power series for $`\mathbb{E}\alpha^{\tau_2}`$ obtained from Theorem 5.2.3 and (5.2.21), is in the previous card.)
2. Use the reflection principle to determine $`\mathbb{P}\{\tau_2=2k\}`$, $`k=1,2,\dots`$.

* **Exercise 5.5 (Joint distribution of random walk and maximum-to-date) (p. 140):** Let $`M_n`$ be a symmetric random walk, and define its maximum-to-date process $`M_n^*=\max_{1\le k\le n}M_k`$ (Eq. 5.7.2). Let $`n`$ and $`m`$ be even positive integers, and let $`b`$ be an even integer less than or equal to $`m`$. Assume $`m\le n`$ and $`2m-b\le n`$.
1. Use an argument based on reflected paths to show that $`\mathbb{P}\{M_n^*\ge m, M_n=b\}=\mathbb{P}\{M_n=2m-b\}=\frac{n!}{\left(\frac{n-b}{2}+m\right)!\left(\frac{n+b}{2}-m\right)!}\left(\frac12\right)^n`$.
2. If the random walk is asymmetric with probability $`p`$ for an up step and probability $`q=1-p`$ for a down step, where $`0\lt p\lt1`$, what is $`\mathbb{P}\{M_n^*\ge m, M_n=b\}`$?

## 7. Cross-references

* **Section 5.2 (previous card):** gives the moment-generating-function proof of Theorem 5.2.5 (Eq. 5.2.22), which this section re-derives combinatorially.
* **Brownian motion (Volume II):** the book states explicitly that this same reflection idea will be reused in the study of Brownian motion, without citing a specific chapter at this point (p. 127).
