## 1. Concept and context

The concept of conditional expectation formalizes the process of updating estimates of a random variable as new information is revealed over time. By averaging a contingent payoff over all future continuations of a coin-toss sequence based on the tosses already observed, the conditional expectation resolves into a new random variable representing a dynamic estimate at that intermediate time. This mathematical construction acts as the essential bridge between the static, time-zero expectations of Section 2.2 and the dynamic, multiperiod martingales developed in the rest of the book (Section 2.3, pp. 31–36).

## 2. Formal definitions

* $`n`$: Given and fixed time index satisfying $`1 \le n \le N`$.
* $`\omega_1 \dots \omega_n`$: Given and fixed sequence of the first $`n`$ coin tosses.
* $`\omega_{n+1} \dots \omega_N`$: Continuation sequence of coin tosses, with $`2^{N-n}`$ possible continuations.
* $`\#H(\omega_{n+1} \dots \omega_N)`$: Number of heads in the continuation sequence.
* $`\#T(\omega_{n+1} \dots \omega_N)`$: Number of tails in the continuation sequence.
* $`\tilde{\mathbb{E}}_n[X]`$: Conditional expectation of $`X`$ based on the information at time $`n`$, computed with the risk-neutral probabilities $`\tilde{p}`$ and $`\tilde{q}`$ (Definition 2.3.1, p. 32).
* $`\mathbb{E}_n[X]`$: The same conditional expectation computed with the actual probabilities $`p`$ and $`q`$ (p. 33).
* $`\tilde{\mathbb{E}}_0[X]`$: Conditional expectation based on no information, defined as $`\tilde{\mathbb{E}}_0[X] = \tilde{\mathbb{E}}X`$ (Definition 2.3.1 continued, p. 33).
* $`\tilde{\mathbb{E}}_N[X]`$: Conditional expectation based on knowledge of all $`N`$ coin tosses, defined as $`\tilde{\mathbb{E}}_N[X] = X`$ (Definition 2.3.1 continued, p. 33).

## 3. Key equations

```math
\tilde{p} = \frac{1+r-d}{u-d}, \quad \tilde{q} = \frac{u-1-r}{u-d} \quad \text{(2.3.1)}
```

```math
\frac{\tilde{p}u+\tilde{q}d}{1+r} = 1 \quad \text{(2.3.2)}
```

```math
S_n(\omega_1 \dots \omega_n) = \frac{1}{1+r} [ \tilde{p} S_{n+1}(\omega_1 \dots \omega_n H) + \tilde{q} S_{n+1}(\omega_1 \dots \omega_n T) ] \quad \text{(2.3.3)}
```

```math
\tilde{\mathbb{E}}_n [S_{n+1}](\omega_1 \dots \omega_n) = \tilde{p} S_{n+1}(\omega_1 \dots \omega_n H) + \tilde{q} S_{n+1}(\omega_1 \dots \omega_n T) \quad \text{(2.3.4)}
```

```math
S_n = \frac{1}{1+r} \tilde{\mathbb{E}}_n [S_{n+1}] \quad \text{(2.3.5)}
```

```math
\tilde{\mathbb{E}}_n [X](\omega_1 \dots \omega_n) = \sum_{\omega_{n+1} \dots \omega_N} \tilde{p}^{\#H(\omega_{n+1} \dots \omega_N)} \tilde{q}^{\#T(\omega_{n+1} \dots \omega_N)} X(\omega_1 \dots \omega_n \omega_{n+1} \dots \omega_N) \quad \text{(2.3.6)}
```

```math
\tilde{\mathbb{E}}_0[X] = \tilde{\mathbb{E}}X \quad \text{(2.3.7)}
```

```math
\tilde{\mathbb{E}}_N[X] = X \quad \text{(2.3.8)}
```

## 4. Assumptions and domain of validity

* **Random Variables:** $`X`$ and $`Y`$ must be random variables depending on the first $`N`$ tosses of a coin.
* **Time Horizon:** The conditional expectation index $`n`$ must lie in the range $`0 \le n \le N`$.
* **Probabilities:** Theorem 2.3.2 is stated for conditional expectations computed under the actual probabilities $`p`$ and $`q`$, and the analogous results hold under the risk-neutral probabilities $`\tilde{p}`$ and $`\tilde{q}`$ (p. 33). The weights in (2.3.6) are the probabilities of the continuations when the tosses are independent with the same probability of a head on each toss, the setting of Section 2.1 (p. 25); Definition 6.2.2 (p. 150) generalizes the definition to nonindependent coin tosses.
* **Conditional Jensen's Inequality (Theorem 2.3.2 (v)):** $`\varphi(x)`$ must be a convex function of the dummy variable $`x`$ (p. 34).

## 5. Theorems and proof outline

**Theorem 2.3.2 (Fundamental properties of conditional expectations):** Let $`N`$ be a positive integer, and let $`X`$ and $`Y`$ be random variables depending on the first $`N`$ coin tosses. Let $`0 \le n \le N`$ be given. The following properties hold under both the actual probabilities ($`\mathbb{E}_n`$) and risk-neutral probabilities ($`\tilde{\mathbb{E}}_n`$) (pp. 33–34):

1. **Linearity of conditional expectations:** For all constants $`c_1`$ and $`c_2`$, $`\mathbb{E}_n[c_1 X + c_2 Y] = c_1 \mathbb{E}_n[X] + c_2 \mathbb{E}_n[Y]`$.
2. **Taking out what is known:** If $`X`$ actually depends only on the first $`n`$ coin tosses, then $`\mathbb{E}_n[XY] = X \cdot \mathbb{E}_n[Y]`$.
3. **Iterated conditioning:** If $`0 \le n \le m \le N`$, then $`\mathbb{E}_n[\mathbb{E}_m[X]] = \mathbb{E}_n[X]`$. In particular, $`\mathbb{E}[\mathbb{E}_m[X]] = \mathbb{E}[X]`$.
4. **Independence:** If $`X`$ depends only on tosses $`n+1`$ through $`N`$, then $`\mathbb{E}_n[X] = \mathbb{E}X`$.
5. **Conditional Jensen's inequality:** If $`\varphi(x)`$ is a convex function of the dummy variable $`x`$, then $`\mathbb{E}_n[\varphi(X)] \ge \varphi(\mathbb{E}_n[X])`$.

*Proof outline (the book proves Theorem 2.3.2 in Appendix A, pp. 177–179, and illustrates properties (i)–(iv) with Examples 2.3.3–2.3.6, pp. 34–36, using* $`p=\frac23`$, $`q=\frac13`$ *in Figure 2.3.1):*
1. **Proof of (i) Linearity:** Expressing $`\mathbb{E}_n[c_1 X + c_2 Y]`$ as a summation over the remaining coin tosses $`\omega_{n+1} \dots \omega_N`$ under Definition 2.3.1 allows the summation to be split into two parts due to algebraic linearity of sums. The constants $`c_1`$ and $`c_2`$ factor outside their respective sums (Illustrated in Example 2.3.3).
2. **Proof of (ii) Taking out what is known:** Since $`X`$ depends only on the first $`n`$ tosses, for any fixed sequence $`\omega_1 \dots \omega_n`$, the term $`X(\omega_1 \dots \omega_n)`$ is constant relative to the summation over future outcomes $`\omega_{n+1} \dots \omega_N`$ and factors out of the sum (Illustrated in Example 2.3.4).
3. **Proof of (iii) Iterated conditioning:** Let $`Z = \mathbb{E}_m[X]`$, which depends only on $`\omega_1 \dots \omega_m`$. Since $`n \le m`$, $`\mathbb{E}_n[Z]`$ reduces to a sum over tosses $`n+1`$ through $`m`$. Substituting the definition of $`Z`$ (which sums over tosses $`m+1`$ through $`N`$) yields a double summation over all tosses from $`n+1`$ through $`N`$, collapsing into the single-stage sum $`\mathbb{E}_n[X]`$ (Illustrated in Example 2.3.5).
4. **Proof of (iv) Independence:** Since $`X`$ depends only on tosses $`n+1`$ through $`N`$, the sum that defines $`\mathbb{E}_n[X]`$ does not depend on $`\omega_1 \dots \omega_n`$. Multiplying it by the sum of the probabilities of the first $`n`$ tosses, which equals $`1`$, turns it into the sum over all $`\omega_1 \dots \omega_N`$ that defines $`\mathbb{E}X`$ (Illustrated in Example 2.3.6).
5. **Proof of (v) Conditional Jensen's inequality:** Characterize the convex function $`\varphi`$ as the maximum of all linear functions $`\ell`$ lying below it, as in the proof of Theorem 2.2.5. For any such $`\ell`$, $`\mathbb{E}_n[\varphi(X)] \ge \mathbb{E}_n[\ell(X)] = \ell(\mathbb{E}_n[X])`$ by linearity. Taking the maximum over all such $`\ell`$ yields $`\varphi(\mathbb{E}_n[X])`$.

## 6. Exercises in this section

**There are no exercises in Section 2.8 of the book that are specific and exclusive to Section 2.3.**

Instead, the fundamental properties of conditional expectations established in Theorem 2.3.2 are tools for exercises transcribed in other cards of Chapter 2:
* **Exercise 2.4** (`07_martingales.md`): its part (i) asks to show, using the properties of Theorem 2.3.2, that the symmetric random walk is a martingale.
* **Exercise 2.5** (`08_markov_processes.md`): showing that $`I_n=\sum_{j=0}^{n-1}M_j(M_{j+1}-M_j)`$ is a Markov process.
* **Exercise 2.6** (`07_martingales.md`): showing that the discrete-time stochastic integral is a martingale.
* **Exercise 2.11** (`07_martingales.md`): its part (ii) asks to show put-call parity $`C_n = F_n + P_n`$ using the linearity of conditional expectations.

## 7. Cross-references

* **Chapter 1 (Sections 1.1, 1.2):** The multiperiod stock price tree and parameters $`u,d,r`$ supply the primary random variables analyzed here.
* **Sections 2.1 and 2.2:** Introduce finite probability spaces and define the unconditional expectation operator $`\mathbb{E}X`$.
* **Section 2.4:** Direct application of Theorem 2.3.2 to define and analyze martingales, submartingales, and supermartingales.
* **Section 2.5:** Introduces Markov processes and the Independence Lemma (Lemma 2.5.3), which the book presents as a generalization of the "taking out what is known" property of Theorem 2.3.2(ii) (p. 47).
* **Section 3.2:** Employs iterated conditioning and taking out what is known to establish properties of the Radon-Nikodým derivative process $`Z_n`$.
* **Section 6.2:** Definition 6.2.2 (p. 150) generalizes Definition 2.3.1 to nonindependent coin tosses. Remark 6.2.3 states that it satisfies all the properties of Theorem 2.3.2, and Exercise 6.1 asks to prove them; see the note in `20_binomial_interest_rate_model.md`, according to which property (iv) fails when the tosses are not independent.
