## 1. Concept and context

The Radon-Nikodým derivative $`Z`$ of Section 3.1 depends on all $`N`$ coin tosses of the model. To obtain related random variables that depend on fewer coin tosses, $`Z`$ is estimated based on the information at time $`n\lt N`$, that is, by its conditional expectation under the actual probability measure. Theorem 3.2.1 shows that such successive estimates form a martingale: they become more precise with time but have no tendency to rise or fall. The resulting Radon-Nikodým derivative process $`Z_n`$ starts at $`Z_0=1`$ and ends at $`Z_N=Z`$ (Definition 3.2.4). Lemmas 3.2.5 and 3.2.6 use $`Z_n`$ to relate unconditional and conditional expectations under the actual and risk-neutral measures, and Theorem 3.2.7 gives a variety of formulations of the risk-neutral pricing formula, the last of which, written with the state price density process $`\zeta_n`$, involves only the actual probability measure (Section 3.2, pp. 65–70).

## 2. Formal definitions

* **Definition 3.2.4 (Radon-Nikodým derivative process) (p. 67):** In an $`N`$-period binomial model, let $`\mathbb{P}`$ be the actual probability measure, $`\tilde{\mathbb{P}}`$ the risk-neutral probability measure, and assume that $`\mathbb{P}(\omega)\gt0`$ and $`\tilde{\mathbb{P}}(\omega)\gt0`$ for every sequence of coin tosses $`\omega`$. Define the Radon-Nikodým derivative (random variable) $`Z(\omega)=\tilde{\mathbb{P}}(\omega)/\mathbb{P}(\omega)`$ for every $`\omega`$. The *Radon-Nikodým derivative process* is $`Z_n`$ of (3.2.2). In particular, $`Z_N=Z`$ and $`Z_0=1`$.
* **State price density process ($`\zeta_n`$):** The process defined by (3.2.7) in Theorem 3.2.7 (p. 70).
* **$`Z_n(\omega_1 \dots \omega_n)`$ as a ratio of probabilities:** For each $`n`$, $`Z_n(\omega_1\dots\omega_n)`$ is the ratio of the risk-neutral probability and the actual probability of obtaining the sequence of coin tosses $`\omega_1\dots\omega_n`$ (p. 69).

## 3. Key equations

```math
Z_n = \mathbb{E}_n Z, \quad n = 0, 1, \dots, N \quad \text{(3.2.1)}
```

*(Theorem 3.2.1, p. 66:* $`Z`$ *is any random variable in an* $`N`$*-period binomial model;* $`Z_n`$ *is a martingale under* $`\mathbb{P}`$.)

```math
Z_n = \mathbb{E}_n[Z], \quad n = 0, 1, \dots, N \quad \text{(3.2.2)}
```

*(Definition 3.2.4, p. 67: here* $`Z=\tilde{\mathbb{P}}(\omega)/\mathbb{P}(\omega)`$ *is the Radon-Nikodým derivative; in particular* $`Z_N=Z`$ *and* $`Z_0=1`$*. The book prints the same formula as (3.2.1) and (3.2.2).)*

```math
\tilde{\mathbb{E}}Y = \mathbb{E}[Z_n Y] \quad \text{(3.2.3)}
```

*(Lemma 3.2.5, p. 68: for any random variable* $`Y`$ *depending only on the first* $`n`$ *coin tosses.)*

```math
Z_n(\omega_1 \dots \omega_n) = \left(\frac{\tilde{p}}{p}\right)^{\#H(\omega_1\dots\omega_n)} \left(\frac{\tilde{q}}{q}\right)^{\#T(\omega_1\dots\omega_n)} \quad \text{(3.2.4)}
```

```math
\tilde{\mathbb{E}}_n [Y] = \frac{1}{Z_n} \mathbb{E}_n [Z_m Y] \quad \text{(3.2.5)}
```

*(Lemma 3.2.6, p. 69: for* $`n \le m`$ *and* $`Y`$ *depending only on the first* $`m`$ *coin tosses.)*

```math
V_n = \tilde{\mathbb{E}}_n\left[\frac{V_N}{(1+r)^{N-n}}\right] = \frac{(1+r)^n}{Z_n}\mathbb{E}_n\left[\frac{Z_N V_N}{(1+r)^N}\right] = \frac{1}{\zeta_n}\mathbb{E}_n[\zeta_N V_N] \quad \text{(3.2.6)}
```

```math
\zeta_n = \frac{Z_n}{(1+r)^n}, \quad n = 0, 1, \dots, N \quad \text{(3.2.7)}
```

## 4. Assumptions and domain of validity

* **Strict positivity of paths:** Definition 3.2.4 assumes $`\mathbb{P}(\omega)\gt0`$ and $`\tilde{\mathbb{P}}(\omega)\gt0`$ for every sequence of coin tosses $`\omega`$, so that $`Z(\omega)`$, and hence $`Z_n`$, is defined (p. 67).
* **Information adaptedness:** Lemma 3.2.5 requires $`Y`$ to depend only on the first $`n`$ coin tosses, and Lemma 3.2.6 requires $`n\le m`$ and $`Y`$ to depend only on the first $`m`$ coin tosses (pp. 68–69).
* **No-arbitrage condition:** Theorem 3.2.7 assumes $`0\lt d\lt1+r\lt u`$ and positive actual probabilities $`p`$ and $`q`$, so that the risk-neutral probabilities $`\tilde p`$ and $`\tilde q`$ are also both positive (pp. 69–70).

## 5. Theorems and proof outline

**Theorem 3.2.1 (Martingale property of $`Z_n`$) (p. 66):** Let $`Z`$ be a random variable in an $`N`$-period binomial model. Define $`Z_n=\mathbb{E}_nZ`$, $`n=0,1,\dots,N`$ (3.2.1). Then $`Z_n`$, $`n=0,1,\dots,N`$, is a martingale under $`\mathbb{P}`$.

*Proof outline:*

1. To verify the martingale property, show $`\mathbb{E}_n[Z_{n+1}]=Z_n`$ for every $`n \in \{0,\dots,N-1\}`$.
2. Substitute $`Z_{n+1}=\mathbb{E}_{n+1}[Z]`$: $`\mathbb{E}_n[Z_{n+1}]=\mathbb{E}_n[\mathbb{E}_{n+1}[Z]]`$.
3. Apply iterated conditioning (Theorem 2.3.2(iii)): $`\mathbb{E}_n[\mathbb{E}_{n+1}[Z]]=\mathbb{E}_n[Z]`$.
4. Recognize the result as the definition of $`Z_n`$, proving $`Z_n=\mathbb{E}_n[Z_{n+1}]`$.

**Remark 3.2.2 (p. 66):** Although Theorem 3.2.1 is stated for the probability measure $`\mathbb{P}`$, the analogous theorem is true under the risk-neutral probability measure $`\tilde{\mathbb{P}}`$. The proof is the same.

**Example 3.2.3 (Radon-Nikodým process in the three-period model) (pp. 66–67):** Recomputes the $`Z_n`$ process for the three-period model of Example 3.1.2 (Figure 3.2.1), where $`p=2/3`$, $`q=1/3`$, $`\tilde{p}=\tilde{q}=1/2`$, $`r=1/4`$.

*Computation:*

1. **Terminal values:** $`Z_3(\omega)=Z(\omega)`$ for all 8 paths, from (3.1.5).
2. **$`Z_2`$:** e.g. $`Z_2(HH)=pZ_3(HHH)+qZ_3(HHT)=\frac{2}{3}\cdot\frac{27}{64}+\frac{1}{3}\cdot\frac{27}{32}=\frac{9}{16}`$. Similarly $`Z_2(HT)=Z_2(TH)=\frac{9}{8}`$ and $`Z_2(TT)=\frac{9}{4}`$.
3. **$`Z_1`$:** by the martingale formula $`Z_1=\mathbb{E}_1[Z_2]`$ of Theorem 3.2.1, $`Z_1(H)=pZ_2(HH)+qZ_2(HT)=\frac{2}{3}\cdot\frac{9}{16}+\frac{1}{3}\cdot\frac{9}{8}=\frac{3}{4}`$ and $`Z_1(T)=\frac{2}{3}\cdot\frac{9}{8}+\frac{1}{3}\cdot\frac{9}{4}=\frac{3}{2}`$.
4. **$`Z_0`$:** $`Z_0=pZ_1(H)+qZ_1(T)=\frac{2}{3}\cdot\frac{3}{4}+\frac{1}{3}\cdot\frac{3}{2}=1`$, matching $`Z_0=\mathbb{E}Z=1`$ from Theorem 3.1.1(ii).

**Lemma 3.2.5 (p. 68):** Assume the conditions of Definition 3.2.4. Let $`n`$ be a positive integer between $`0`$ and $`N`$, and let $`Y`$ be a random variable depending only on the first $`n`$ coin tosses. Then $`\tilde{\mathbb{E}}Y=\mathbb{E}[Z_nY]`$ (3.2.3).

*Proof outline:*

1. By Theorem 3.1.1(iii), $`\tilde{\mathbb{E}}Y=\mathbb{E}[ZY]`$.
2. By iterated conditioning (Theorem 2.3.2(iii)): $`\mathbb{E}[ZY]=\mathbb{E}[\mathbb{E}_n[ZY]]`$.
3. Since $`Y`$ depends only on the first $`n`$ tosses, apply "taking out what is known" (Theorem 2.3.2(ii)): $`\mathbb{E}[\mathbb{E}_n[ZY]]=\mathbb{E}[Y\mathbb{E}_n[Z]]`$.
4. By the definition of $`Z_n`$: $`\mathbb{E}[Y\mathbb{E}_n[Z]]=\mathbb{E}[YZ_n]`$.

**Lemma 3.2.6 (p. 69):** Assume the conditions of Definition 3.2.4. Let $`n\le m`$ be positive integers between $`0`$ and $`N`$, and let $`Y`$ be a random variable depending only on the first $`m`$ coin tosses. Then $`\tilde{\mathbb{E}}_n[Y]=\frac{1}{Z_n}\mathbb{E}_n[Z_mY]`$ (3.2.5).

*Proof outline:*

1. Write $`\tilde{\mathbb{E}}_n[Y](\omega_1\dots\omega_n)`$ as a sum over the tosses $`\omega_{n+1}\dots\omega_m`$ of $`Y(\omega_1\dots\omega_m)`$ weighted by $`\tilde{p}^{\#H(\omega_{n+1}\dots\omega_m)}\tilde{q}^{\#T(\omega_{n+1}\dots\omega_m)}`$.
2. Multiply and divide so that the factor $`\left(\frac{p}{\tilde p}\right)^{\#H(\omega_1\dots\omega_n)}\left(\frac{q}{\tilde q}\right)^{\#T(\omega_1\dots\omega_n)}`$ stands outside the sum, while inside the sum $`Y(\omega_1\dots\omega_m)`$ is multiplied by $`\left(\frac{\tilde p}{p}\right)^{\#H(\omega_1\dots\omega_m)}\left(\frac{\tilde q}{q}\right)^{\#T(\omega_1\dots\omega_m)}`$ and by the actual probabilities $`p^{\#H(\omega_{n+1}\dots\omega_m)}q^{\#T(\omega_{n+1}\dots\omega_m)}`$.
3. By (3.2.4), the factor outside the sum is $`1/Z_n(\omega_1\dots\omega_n)`$ and the ratio inside the sum is $`Z_m(\omega_1\dots\omega_m)`$. (The book prints the factor outside the sum as $`1/Z(\omega_1\dots\omega_n)`$; since it depends only on the first $`n`$ tosses and is the reciprocal of (3.2.4), it is $`1/Z_n(\omega_1\dots\omega_n)`$. This correction is our reading, not one stated in the book.)
4. Recognize the remaining sum as $`\mathbb{E}_n[YZ_m](\omega_1\dots\omega_n)`$, yielding $`\tilde{\mathbb{E}}_n[Y]=\frac{1}{Z_n}\mathbb{E}_n[Z_mY]`$.

**Theorem 3.2.7 (pp. 69–70):** Consider an $`N`$-period binomial model with $`0\lt d\lt1+r\lt u`$. Assume that the actual probability for head, $`p`$, and the actual probability for tail, $`q`$, are positive. The risk-neutral probabilities for head and tail are given, as usual, by $`\tilde p=\frac{1+r-d}{u-d}`$, $`\tilde q=\frac{u-1-r}{u-d}`$, and these also are both positive. Let $`\mathbb{P}`$ and $`\tilde{\mathbb{P}}`$ denote the corresponding actual and risk-neutral probability measures, respectively, let $`Z`$ be the Radon-Nikodým derivative of $`\tilde{\mathbb{P}}`$ with respect to $`\mathbb{P}`$, and let $`Z_n`$, $`n=0,1,\dots,N`$, be the Radon-Nikodým derivative process. Consider a derivative security whose payoff $`V_N`$ may depend on all $`N`$ coin tosses. For $`n=0,1,\dots,N`$, the price at time $`n`$ of this derivative security is given by (3.2.6), where the state price density process $`\zeta_n`$ is defined by (3.2.7).

*Proof outline:*

1. The first equality in (3.2.6) is the risk-neutral pricing formula (2.4.11) of Chapter 2.
2. The second equality follows from Lemma 3.2.6.
3. The third equality is just a matter of the definition of $`\zeta_n`$.

## 6. Exercises in this section

* **Exercise 3.3 (p. 84):** Using the stock price model of Figure 3.1.1 and the actual probabilities $`p=2/3`$, $`q=1/3`$, define the estimates of $`S_3`$ at various times by $`M_n=\mathbb{E}_n[S_3]`$, $`n=0,1,2,3`$. Fill in the values of $`M_n`$ in a tree like that of Figure 3.1.1. Verify that $`M_n`$, $`n=0,1,2,3`$, is a martingale.

* **Exercise 3.4, parts (iii)–(iv) (p. 84):** This problem refers to the model of Example 3.1.2, whose Radon-Nikodým process $`Z_n`$ appears in Figure 3.2.1. (Parts (i)–(ii), computing $`\zeta_3(\omega)`$ and pricing the Asian option of Exercise 1.8 via (3.1.10), are covered in 09_change_of_measure.md.)
3. Compute also the state price densities $`\zeta_2(HT)=\zeta_2(TH)`$.
4. Use the risk-neutral pricing formula (3.2.6) in the form $`V_2(HT)=\frac{1}{\zeta_2(HT)}\mathbb{E}_2[\zeta_3V_3](HT)`$, $`V_2(TH)=\frac{1}{\zeta_2(TH)}\mathbb{E}_2[\zeta_3V_3](TH)`$ to compute $`V_2(HT)`$ and $`V_2(TH)`$. You should get $`V_2(HT)=v_2(4,16)`$ and $`V_2(TH)=v_2(4,10)`$, where $`v_2(s,y)`$ was computed in part (ii) of Exercise 1.8 of Chapter 1. Note that $`V_2(HT)\neq V_2(TH)`$.

* **Exercise 3.5 (Stochastic volatility, random interest rate) (p. 85):** Applies formula (3.2.6), in a version that does not use the risk-neutral measure, to the two-period model of Exercise 2.9 of Chapter 2, where the up factor, the down factor and the interest rate depend on the coin tosses. It is covered, together with Exercises 1.9 and 2.9, in 19_stochastic_volatility_random_interest_rate.md.

## 7. Cross-references

* **Theorem 2.3.2 (Chapter 2, p. 33):** Iterated conditioning (iii) and taking out what is known (ii) are the core justifications for Theorem 3.2.1, Lemma 3.2.5, and Lemma 3.2.6.
* **Theorem 2.4.7 (Chapter 2, p. 42):** The risk-neutral pricing formula (2.4.11), which is the first equality in (3.2.6).
* **Example 3.1.2 (Chapter 3, pp. 62–64):** Supplies the joint probabilities, risk-neutral probabilities, and parameters ($`p=2/3,q=1/3,\tilde{p}=\tilde{q}=1/2,r=1/4`$) used in Example 3.2.3 and Exercise 3.4.
* **Exercise 1.8 (Chapter 1, p. 22):** Defines the three-period Asian call option whose intermediate and terminal pricing is verified via state price densities in Exercise 3.4.
* **Exercise 3.5 (p. 85) and Chapter 6:** Exercise 3.5 is covered in 19_stochastic_volatility_random_interest_rate.md. In Section 6.4 (pp. 160–161; 22_forward_measures.md), "following the development in Section 3.2", the book defines the Radon-Nikodým derivative process $`Z_{n,m}=\tilde{\mathbb{E}}_nZ_{m,m}`$ of the $`m`$-forward measure (Eq. 6.4.3) and obtains (6.4.4) and (6.4.5) "according to Lemma 3.2.5" and "according to Lemma 3.2.6" (p. 161).
