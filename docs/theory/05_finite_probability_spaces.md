## 1. Concept and context

Sections 2.1 and 2.2 construct the discrete-time probability space that underpins the entire multiperiod binomial model. Section 2.1 formalizes the notion of coin-toss space and path probabilities by defining finite probability spaces and events (Section 2.1, p. 25). Section 2.2 introduces random variables as real-valued functions on these spaces, along with their distributions and expectations, culminating in Jensen's inequality, which governs how convex functions behave under the expectation operator (Section 2.2, p. 27).

## 2. Formal definitions

* **$`\Omega`$**: Sample space — a nonempty finite set whose elements $`\omega`$ represent the possible outcomes of the coin-tossing experiment.
* **$`\mathbb{P}`$**: Probability measure — a function assigning to each $`\omega \in \Omega`$ a number in $`[0,1]`$ such that the probabilities of all outcomes sum to $`1`$ (Definition 2.1.1, p. 26).
* **$`A`$**: An event — any subset of $`\Omega`$.
* **$`X`$**: A random variable — a real-valued function defined on $`\Omega`$ (sometimes also permitted to take the values $`+\infty`$ and $`-\infty`$) (Definition 2.2.1, p. 27).
* **Distribution of $`X`$**: the specification of the probabilities that $`X`$ takes each of its possible values, denoted $`\mathbb{P}\{X=j\}`$ (p. 27, illustrated in Example 2.2.3, pp. 28–29; described in the text, not a separately numbered definition).
* **$`\mathbb{E}X`$**: Expectation of $`X`$ (Definition 2.2.4, p. 29). When computed under the risk-neutral measure $`\tilde{\mathbb{P}}`$, denoted $`\tilde{\mathbb{E}}X`$.
* **$`\text{Var}(X)`$**: Variance of $`X`$ (Definition 2.2.4, p. 29).

## 3. Key equations

```math
\Omega = \{HHH, HHT, HTH, HTT, THH, THT, TTH, TTT\} \quad \text{(2.1.1)}
```

```math
\mathbb{P}(HHH)=p^3,\ \mathbb{P}(HHT)=p^2q,\ \mathbb{P}(HTH)=p^2q,\ \mathbb{P}(HTT)=pq^2,
```

```math
\mathbb{P}(THH)=p^2q,\ \mathbb{P}(THT)=pq^2,\ \mathbb{P}(TTH)=pq^2,\ \mathbb{P}(TTT)=q^3 \quad \text{(2.1.2)}
```

```math
\mathbb{P}(\text{First toss is a head}) = \mathbb{P}(HHH)+\mathbb{P}(HHT)+\mathbb{P}(HTH)+\mathbb{P}(HTT) = (p^3+p^2q)+(p^2q+pq^2) = p^2(p+q)+pq(p+q) = p^2+pq = p(p+q) = p \quad \text{(2.1.3)}
```

```math
\sum_{\omega \in \Omega} \mathbb{P}(\omega) = 1 \quad \text{(2.1.4)}
```

```math
\mathbb{P}(A) = \sum_{\omega \in A} \mathbb{P}(\omega) \quad \text{(2.1.5)}
```

```math
\mathbb{P}(\Omega) = 1 \quad \text{(2.1.6)}
```

*If* $`A`$ *and* $`B`$ *are disjoint subsets of* $`\Omega`$ *(p. 26):*

```math
\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B) \quad \text{(2.1.7)}
```

*Definition 2.2.4 — expectation (p. 29):*

```math
\mathbb{E}X = \sum_{\omega \in \Omega} X(\omega)\mathbb{P}(\omega)
```

```math
\varphi(x) = \max\{\ell(x);\ \ell \text{ is linear and } \ell(y) \le \varphi(y) \text{ for all } y \in \mathbb{R}\} \quad \text{(2.2.1)}
```

*Exercise 2.1(ii) (p. 55):*

```math
\mathbb{P}\left(\bigcup_{n=1}^N A_n\right) \le \sum_{n=1}^N \mathbb{P}(A_n) \quad \text{(2.8.1)}
```

## 4. Assumptions and domain of validity

* **Finiteness of $`\Omega`$:** Definition 2.1.1 requires $`\Omega`$ to be a nonempty finite set (p. 26). The sample space view of probability theory goes back to Kolmogorov, who developed it in a way that extends to infinite probability spaces; the book takes up this subject in Chapters 1 and 2 of Volume II (Section 2.7, p. 54).
* **$`\mathbb{P}`$ well-defined:** requires $`0 \le \mathbb{P}(\omega) \le 1`$ for every $`\omega`$ and $`\sum_\omega \mathbb{P}(\omega)=1`$ (Eq. 2.1.4). Outcomes with $`\mathbb{P}(\omega)=0`$ are explicitly permitted: they are outcomes of the experiment that are sure not to occur (p. 26).
* **Jensen's inequality (Theorem 2.2.5):** stated for a random variable $`X`$ on a finite probability space and a convex function $`\varphi`$ of a dummy variable $`x`$ (p. 30).

## 5. Theorems and proof outline

**Theorem 2.2.5 (Jensen's inequality):** Let $`X`$ be a random variable on a finite probability space, and let $`\varphi(x)`$ be a convex function of a dummy variable $`x`$. Then $`\mathbb{E}[\varphi(X)] \ge \varphi(\mathbb{E}X)`$ (p. 30).

*Proof outline:*

1. A convex function equals the maximum of all linear functions lying below it (Eq. 2.2.1).
2. For any point $`x`$, convexity guarantees a "support line" $`\ell`$ with $`\ell(x)=\varphi(x)`$ and $`\ell(y)\le\varphi(y)`$ for all $`y`$ (Figure 2.2.1, p. 31).
3. For any such $`\ell`$, $`\ell(X(\omega)) \le \varphi(X(\omega))`$ for every $`\omega`$; taking expectations preserves the inequality: $`\mathbb{E}[\varphi(X)] \ge \mathbb{E}[\ell(X)]`$.
4. By linearity of expectation, $`\mathbb{E}[\ell(X)] = \ell(\mathbb{E}X)`$.
5. Since this holds for every such $`\ell`$, it holds for the maximum over all of them evaluated at $`\mathbb{E}X`$, which equals $`\varphi(\mathbb{E}X)`$ by step 1.

## 6. Exercises in this section

* **Exercise 2.1 (pp. 54–55):** Using Definition 2.1.1, show the following.
1. If $`A`$ is an event and $`A^c`$ denotes its complement, then $`\mathbb{P}(A^c) = 1-\mathbb{P}(A)`$.
2. If $`A_1, A_2, \dots, A_N`$ is a finite set of events, then (2.8.1) holds. If the events $`A_1, A_2, \dots, A_N`$ are disjoint, then equality holds in (2.8.1).

* **Exercise 2.2 (p. 55):** Consider the stock price $`S_3`$ in Figure 2.3.1.
1. What is the distribution of $`S_3`$ under the risk-neutral probabilities $`\tilde p=\frac12`$, $`\tilde q=\frac12`$?
2. Compute $`\tilde{\mathbb{E}}S_1`$, $`\tilde{\mathbb{E}}S_2`$, and $`\tilde{\mathbb{E}}S_3`$. What is the average rate of growth of the stock price under $`\tilde{\mathbb{P}}`$?
3. Answer (i) and (ii) again under the actual probabilities $`p=\frac23`$, $`q=\frac13`$.

## 7. Cross-references

* **Chapter 1 (Sections 1.1, 1.2):** the multiperiod stock price tree and parameters $`u,d,r`$ supply the primary random variables analyzed here.
* **Section 2.3:** the expectation $`\mathbb{E}X`$ is extended to conditional expectation $`\mathbb{E}_n[X]`$; this is also where the general $`p^{\#H}q^{\#T}`$ notation is actually introduced.
* **Theorem 2.3.2(v) (p. 34):** the conditional Jensen's inequality follows from linearity of conditional expectations in the same way that Jensen's inequality follows from linearity of expectations (see the proof of Theorem 2.2.5).
* **Section 2.7 (p. 54) / Volume II, Chapters 1–2:** the sample space view of probability theory dates back to Kolmogorov, who developed it in a way that extends to infinite probability spaces; Volume II takes up this subject.
