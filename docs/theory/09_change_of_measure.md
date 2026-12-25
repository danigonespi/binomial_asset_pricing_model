## 1. Concept and context

In the binomial no-arbitrage pricing model there are two probability measures on the same finite sample space $`\Omega`$ that merit attention: the actual probability measure $`\mathbb{P}`$, the one sought by empirical estimation of the model parameters, and the risk-neutral probability measure $`\tilde{\mathbb{P}}`$, under which the discounted prices of assets are martingales. The two measures give different weights to the asset-price paths, but they agree on which paths are possible and disagree only on what their positive probabilities are. The actual probabilities are the "right" ones; the risk-neutral probabilities are a fictitious but helpful construct, because they neatly summarize the result of solving systems of equations such as (1.1.3)–(1.1.4) of Chapter 1. The Radon-Nikodým derivative $`Z=\tilde{\mathbb{P}}/\mathbb{P}`$ relates expectations under the two measures, and the state price density $`\zeta=Z/(1+r)^N`$ prices any derivative security directly under the actual measure (Section 3.1, pp. 61–65).

## 2. Formal definitions

* **$`\mathbb{P}`$, $`\tilde{\mathbb{P}}`$**: The actual and risk-neutral probability measures on the finite sample space $`\Omega`$, both assumed to give positive probability to every element of $`\Omega`$ (p. 61).
* **$`Z(\omega)`$**: The Radon-Nikodým derivative of $`\tilde{\mathbb{P}}`$ with respect to $`\mathbb{P}`$, the random variable (3.1.1). In this context of a finite sample space it is really a quotient rather than a derivative (p. 61).
* **Definition 3.1.3 (p. 64):** In the $`N`$-period binomial model with actual probability measure $`\mathbb{P}`$ and risk-neutral probability measure $`\tilde{\mathbb{P}}`$, let $`Z`$ denote the Radon-Nikodým derivative of $`\tilde{\mathbb{P}}`$ with respect to $`\mathbb{P}`$, i.e., (3.1.8), where $`\#H(\omega_1\dots\omega_N)`$ denotes the number of heads appearing in the sequence $`\omega_1\dots\omega_N`$ and $`\#T(\omega_1\dots\omega_N)`$ denotes the number of tails appearing in this sequence. The *state price density* random variable is $`\zeta(\omega)`$ of (3.1.9), and $`\zeta(\omega)\mathbb{P}(\omega)`$ is called the *state price* corresponding to $`\omega`$.
* **State price**: $`\zeta(\bar\omega)\mathbb{P}(\bar\omega)`$ is the price at time zero of a contract that pays $`1`$ at time $`N`$ if and only if the coin toss sequence $`\bar\omega`$ occurs; the state price density $`\zeta(\bar\omega)`$ is the time-zero price of this contract per unit of actual probability (pp. 64–65).

## 3. Key equations

```math
Z(\omega) = \frac{\tilde{\mathbb{P}}(\omega)}{\mathbb{P}(\omega)} \quad \text{(3.1.1)}
```

```math
\tilde{\mathbb{E}}Y = \mathbb{E}[ZY] \quad \text{(3.1.2)}
```

```math
\mathbb{P}(HHH)=\frac{8}{27},\ \mathbb{P}(HHT)=\frac{4}{27},\ \mathbb{P}(HTH)=\frac{4}{27},\ \mathbb{P}(HTT)=\frac{2}{27},
```

```math
\mathbb{P}(THH)=\frac{4}{27},\ \mathbb{P}(THT)=\frac{2}{27},\ \mathbb{P}(TTH)=\frac{2}{27},\ \mathbb{P}(TTT)=\frac{1}{27} \quad \text{(3.1.3)}
```

```math
\tilde{\mathbb{P}}(HHH)=\frac{1}{8},\ \tilde{\mathbb{P}}(HHT)=\frac{1}{8},\ \tilde{\mathbb{P}}(HTH)=\frac{1}{8},\ \tilde{\mathbb{P}}(HTT)=\frac{1}{8},
```

```math
\tilde{\mathbb{P}}(THH)=\frac{1}{8},\ \tilde{\mathbb{P}}(THT)=\frac{1}{8},\ \tilde{\mathbb{P}}(TTH)=\frac{1}{8},\ \tilde{\mathbb{P}}(TTT)=\frac{1}{8} \quad \text{(3.1.4)}
```

```math
Z(HHH)=\frac{27}{64},\ Z(HHT)=\frac{27}{32},\ Z(HTH)=\frac{27}{32},\ Z(HTT)=\frac{27}{16},
```

```math
Z(THH)=\frac{27}{32},\ Z(THT)=\frac{27}{16},\ Z(TTH)=\frac{27}{16},\ Z(TTT)=\frac{27}{8} \quad \text{(3.1.5)}
```

```math
V_0 = \tilde{\mathbb{E}}\left[\frac{V_3}{(1+r)^3}\right] = \left(\frac{4}{5}\right)^3\sum_{\omega\in\Omega}V_3(\omega)\tilde{\mathbb{P}}(\omega) \quad \text{(3.1.6)}
```

```math
V_0 = \mathbb{E}\left[\frac{V_3 Z}{(1+r)^3}\right] = \left(\frac{4}{5}\right)^3\sum_{\omega\in\Omega}V_3(\omega)Z(\omega)\mathbb{P}(\omega) \quad \text{(3.1.7)}
```

```math
Z(\omega_1\dots\omega_N) = \frac{\tilde{\mathbb{P}}(\omega_1\dots\omega_N)}{\mathbb{P}(\omega_1\dots\omega_N)} = \left(\frac{\tilde{p}}{p}\right)^{\#H(\omega_1\dots\omega_N)}\left(\frac{\tilde{q}}{q}\right)^{\#T(\omega_1\dots\omega_N)} \quad \text{(3.1.8)}
```

```math
\zeta(\omega) = \frac{Z(\omega)}{(1+r)^N} \quad \text{(3.1.9)}
```

```math
V_0 = \mathbb{E}[\zeta V_N] = \sum_{\omega\in\Omega}V_N(\omega)\zeta(\omega)\mathbb{P}(\omega) \quad \text{(3.1.10)}
```

## 4. Assumptions and domain of validity

* **Equivalence of measures:** Theorem 3.1.1 assumes $`\mathbb{P}(\omega)\gt0`$ and $`\tilde{\mathbb{P}}(\omega)\gt0`$ for every $`\omega\in\Omega`$, so that the quotient (3.1.1) can be formed (p. 61). In finance models, the risk-neutral probability measure and the actual probability measure must always be equivalent: they agree about what is possible and what is impossible (p. 84).
* **Finiteness of $`\Omega`$:** Theorem 3.1.1 is stated for a finite sample space $`\Omega`$; in this context the Radon-Nikodým derivative is really a quotient rather than a derivative (p. 61).
* **Positivity of $`(1+r)`$:** $`\zeta(\omega)`$ in (3.1.9) is well defined and strictly positive because $`1+r\gt d\gt0`$ under the standing no-arbitrage condition $`0\lt d\lt1+r\lt u`$ of Section 1.1. (This is our reading, not a statement of the book.)

## 5. Theorems and proof outline

**Theorem 3.1.1 (Properties of the Radon-Nikodým derivative) (pp. 61–62):** Let $`\mathbb{P}`$ and $`\tilde{\mathbb{P}}`$ be probability measures on a finite sample space $`\Omega`$, assume that $`\mathbb{P}(\omega)\gt0`$ and $`\tilde{\mathbb{P}}(\omega)\gt0`$ for every $`\omega \in \Omega`$, and define the random variable $`Z`$ by (3.1.1). Then we have the following: (i) $`\mathbb{P}(Z\gt0)=1`$; (ii) $`\mathbb{E}Z=1`$; (iii) for any random variable $`Y`$, $`\tilde{\mathbb{E}}Y = \mathbb{E}[ZY]`$ (3.1.2).

*Proof outline:*

1. **Property (i):** It follows immediately from the assumption $`\tilde{\mathbb{P}}(\omega)\gt0`$ for every $`\omega\in\Omega`$, since then $`Z(\omega)\gt0`$ for every $`\omega`$.
2. **Property (ii):** Write $`\mathbb{E}Z = \sum_{\omega\in\Omega} Z(\omega)\mathbb{P}(\omega)`$.
3. Substitute $`Z(\omega)=\tilde{\mathbb{P}}(\omega)/\mathbb{P}(\omega)`$, cancelling $`\mathbb{P}(\omega)`$: $`\mathbb{E}Z = \sum_{\omega\in\Omega}\tilde{\mathbb{P}}(\omega)`$.
4. Since $`\tilde{\mathbb{P}}`$ is a probability measure, this sum equals $`1`$.
5. **Property (iii):** Write $`\tilde{\mathbb{E}}Y = \sum_{\omega\in\Omega}Y(\omega)\tilde{\mathbb{P}}(\omega)`$, then multiply and divide each term by $`\mathbb{P}(\omega)`$ to get $`\sum_{\omega\in\Omega}Y(\omega)Z(\omega)\mathbb{P}(\omega) = \mathbb{E}[ZY]`$.

## 6. Exercises in this section

* **Example 3.1.2 (pp. 62–64):** Consider again the three-period model of Figure 3.1.1, which is the model of Example 1.2.4 ($`S_0=4`$, $`u=2`$, $`d=1/2`$), with $`\Omega=\{HHH,HHT,HTH,HTT,THH,THT,TTH,TTT\}`$. Take $`p=2/3`$, $`q=1/3`$ as the actual probabilities, giving the actual measure (3.1.3). With the interest rate $`r=1/4`$, the risk-neutral probabilities are $`\tilde{p}=\tilde{q}=1/2`$, the risk-neutral measure is (3.1.4), and the Radon-Nikodým derivative of $`\tilde{\mathbb{P}}`$ with respect to $`\mathbb{P}`$ is (3.1.5). The time-zero price of the lookback option of Example 1.2.4 ($`V_3(HHH)=0`$, $`V_3(HHT)=8`$, $`V_3(HTH)=0`$, $`V_3(HTT)=6`$, $`V_3(THH)=0`$, $`V_3(THT)=2`$, $`V_3(TTH)=2`$, $`V_3(TTT)=3.50`$) computed by the risk-neutral pricing formula (3.1.6) and rewritten with the random variable $`Z`$ in (3.1.7) is $`V_0=1.376`$ in both cases, the number determined in Example 1.2.4 to be the cost at time zero of setting up a replicating portfolio. The advantage of (3.1.7) over (3.1.6) is that (3.1.7) makes no reference to the risk-neutral measure; however, it does not simply compute the expected discounted payoff of the option under the actual probability measure, but rather first weights these payoffs using the random variable $`Z`$ (p. 64).

* **Exercise 3.1 (p. 83):** Under the conditions of Theorem 3.1.1, show the following analogues of properties (i)–(iii) of that theorem:
1. $`\tilde{\mathbb{P}}(1/Z\gt0)=1`$;
2. $`\tilde{\mathbb{E}}[1/Z]=1`$;
3. for any random variable $`Y`$, $`\mathbb{E}Y = \tilde{\mathbb{E}}\left[\frac{1}{Z}\cdot Y\right]`$. In other words, $`1/Z`$ facilitates the switch from $`\tilde{\mathbb{E}}`$ to $`\mathbb{E}`$ in the same way $`Z`$ facilitates the switch from $`\mathbb{E}`$ to $`\tilde{\mathbb{E}}`$.

* **Exercise 3.2 (pp. 83–84):** Let $`\mathbb{P}`$ be a probability measure on a finite probability space $`\Omega`$. In this problem, we allow the possibility that $`\mathbb{P}(\omega)=0`$ for some values of $`\omega \in \Omega`$. Let $`Z`$ be a random variable on $`\Omega`$ with the property that $`\mathbb{P}(Z\ge0)=1`$ and $`\mathbb{E}Z=1`$. For $`\omega\in\Omega`$, define $`\tilde{\mathbb{P}}(\omega)=Z(\omega)\mathbb{P}(\omega)`$, and for events $`A\subset\Omega`$, define $`\tilde{\mathbb{P}}(A)=\sum_{\omega\in A}\tilde{\mathbb{P}}(\omega)`$. Show the following.
1. $`\tilde{\mathbb{P}}`$ is a probability measure; i.e., $`\tilde{\mathbb{P}}(\Omega)=1`$.
2. If $`Y`$ is a random variable, then $`\tilde{\mathbb{E}}Y = \mathbb{E}[ZY]`$.
3. If $`A`$ is an event with $`\mathbb{P}(A)=0`$, then $`\tilde{\mathbb{P}}(A)=0`$.
4. Assume that $`\mathbb{P}(Z\gt0)=1`$. Show that if $`A`$ is an event with $`\tilde{\mathbb{P}}(A)=0`$, then $`\mathbb{P}(A)=0`$. (When two probability measures agree which events have probability zero (i.e., $`\mathbb{P}(A)=0`$ if and only if $`\tilde{\mathbb{P}}(A)=0`$), the measures are said to be *equivalent*. From (iii) and (iv), $`\mathbb{P}`$ and $`\tilde{\mathbb{P}}`$ are equivalent under the assumption that $`\mathbb{P}(Z\gt0)=1`$.)
5. Show that if $`\mathbb{P}`$ and $`\tilde{\mathbb{P}}`$ are equivalent, then they agree which events have probability one (i.e., $`\mathbb{P}(A)=1`$ if and only if $`\tilde{\mathbb{P}}(A)=1`$).
6. Construct an example in which we have only $`\mathbb{P}(Z\ge0)=1`$ and $`\mathbb{P}`$ and $`\tilde{\mathbb{P}}`$ are not equivalent.

* **Exercise 3.4, parts (i)–(ii) (p. 84):** This problem refers to the model of Example 3.1.2, whose Radon-Nikodým process $`Z_n`$ appears in Figure 3.2.1. (Parts (iii)–(iv), which use the state price density process $`\zeta_n`$ and formula (3.2.6), are covered in 10_radon_nikodym_derivative_process.md.)
1. Compute the state price densities $`\zeta_3(HHH)`$, $`\zeta_3(HHT)=\zeta_3(HTH)=\zeta_3(THH)`$, $`\zeta_3(HTT)=\zeta_3(THT)=\zeta_3(TTH)`$, $`\zeta_3(TTT)`$ explicitly.
2. Use the numbers computed in (i) in formula (3.1.10) to find the time-zero price of the Asian option of Exercise 1.8 of Chapter 1. You should get $`v_0(4,4)`$ computed in part (ii) of that exercise.

## 7. Cross-references

* **Example 1.2.4 (Chapter 1, p. 14):** Source of the payoffs and of the replicating cost $`V_0=1.376`$ of the three-period lookback option used in Example 3.1.2.
* **Exercise 1.8 (Chapter 1, p. 22):** Formulates the three-period Asian call option priced via state price densities in Exercise 3.4(i)–(ii).
* **Theorem 1.2.2 (Chapter 1, p. 12):** The multiperiod replication algorithm; Example 1.2.4 uses it to obtain the replicating cost $`1.376`$ that (3.1.6) and (3.1.7) reproduce.
* **Theorem 2.4.7 (Chapter 2, p. 42):** The risk-neutral pricing formula (2.4.11), used in (3.1.6) and rewritten in terms of the state price density in (3.1.10).
* **Section 3.2 (pp. 65–70):** Extends the Radon-Nikodým derivative $`Z`$ to the Radon-Nikodým derivative process $`Z_n = \mathbb{E}_n[Z]`$ and the state price density $`\zeta`$ to the state price density process $`\zeta_n`$.
* **Section 3.3 (pp. 70–80):** The state price density $`\zeta`$ appears in the budget constraint (3.3.19)'' $`\mathbb{E}\zeta X_N = X_0`$ of the optimal investment problem, which is solved with a Lagrange multiplier $`\lambda`$.
