## 1. Concept and context

We saw in Example 4.2.1 that it is sometimes optimal to exercise an American put "early" (i.e., before expiration). For an American call on a non-dividend-paying stock, by contrast, there is no advantage to early exercise; this is a consequence of Jensen's inequality for conditional expectations (p. 111). After the proof, the book explains why (p. 113): the discounted intrinsic value of the call is a submartingale (i.e., has a tendency to rise) under the risk-neutral probabilities, whereas the discounted intrinsic value of an American put is not. Jensen's inequality says that the convex payoff of the put imparts to its discounted intrinsic value a tendency to rise over time, but this may be overcome by a second effect: because the owner of the put receives $`K`$ upon exercise, she may exercise early in order to prevent the value of this payment from being discounted away. For low stock prices, this second effect becomes more important than the convexity, and early exercise becomes optimal. For the call, the owner pays $`K`$ and prefers that the value of this payment be discounted away before exercise; this reinforces the convexity effect and makes early exercise undesirable.

## 2. Formal definitions

* **$`g`$**: a convex function $`g:[0,\infty)\to\mathbb R`$ satisfying $`g(0)=0`$ (Figure 4.5.1). For instance, $`g(s)=(s-K)^+`$, the payoff of a call with strike $`K`$ (p. 111).
* **$`g^+(s)=\max\{g(s),0\}`$**: an auxiliary function introduced in the proof (not separately numbered), because under the assumptions of the theorem $`g`$ can take negative values. It takes only nonnegative values, satisfies $`g^+(0)=0`$, and is convex (p. 112).
* **$`V_0^A`$**: the American derivative security's time-zero price (Definition 4.4.1), given by (4.5.2).
* **$`V_0^E`$**: the time-zero price of the corresponding European derivative security (Theorem 2.4.7 of Chapter 2), given by (4.5.3).

## 3. Key equations

```math
g(\lambda s_1+(1-\lambda)s_2)\le\lambda g(s_1)+(1-\lambda)g(s_2), \quad s_1\ge0,\ s_2\ge0,\ 0\le\lambda\le1 \quad \text{(4.5.1)}
```

```math
V_0^A=\max_{\tau\in\mathcal S_0}\tilde{\mathbb E}\Big[\mathbb 1_{\{\tau\le N\}}\frac{1}{(1+r)^\tau}g(S_\tau)\Big] \quad \text{(4.5.2)}
```

```math
V_0^E=\tilde{\mathbb E}\Big[\frac{1}{(1+r)^N}\max\{g(S_N),0\}\Big] \quad \text{(4.5.3)}
```

```math
g^+(\lambda s)\le\lambda g^+(s), \quad s\ge0,\ \lambda\in[0,1] \quad \text{(4.5.4)}
```

```math
g^+\Big(\tilde{\mathbb E}_n\Big[\frac{1}{1+r}S_{n+1}\Big]\Big)\le\tilde{\mathbb E}_n\Big[g^+\Big(\frac{1}{1+r}S_{n+1}\Big)\Big] \quad \text{(4.5.5)}
```

```math
\tilde{\mathbb E}_n\Big[g^+\Big(\frac{1}{1+r}S_{n+1}\Big)\Big]\le\tilde{\mathbb E}_n\Big[\frac{1}{1+r}g^+(S_{n+1})\Big] \quad \text{(4.5.6)}
```

```math
\tilde{\mathbb E}\Big[\frac{1}{(1+r)^{N\wedge\tau}}g^+(S_{N\wedge\tau})\Big]\le\tilde{\mathbb E}\Big[\frac{1}{(1+r)^N}g^+(S_N)\Big]=V_0^E, \quad \tau\in\mathcal S_0 \quad \text{(4.5.7)}
```

*Unnumbered:* the definition $`g^+(s)=\max\{g(s),0\}`$; the bound $`g^+(S_n)\le\tilde{\mathbb E}_n\big[\frac{1}{1+r}g^+(S_{n+1})\big]`$ obtained by putting (4.5.5) and (4.5.6) together, whose multiplication by $`\frac{1}{(1+r)^n}`$ gives the submartingale property $`\frac{1}{(1+r)^n}g^+(S_n)\le\tilde{\mathbb E}_n\big[\frac{1}{(1+r)^{n+1}}g^+(S_{n+1})\big]`$ (p. 112); and the final chain of inequalities, splitting on $`\tau\le N`$ and $`\tau=\infty`$, that reduces (4.5.7) to $`\tilde{\mathbb E}\big[\mathbb 1_{\{\tau\le N\}}\frac{1}{(1+r)^\tau}g(S_\tau)\big]\le V_0^E`$ (p. 113).

## 4. Assumptions and domain of validity

* **Convexity and zero intercept:** $`g`$ convex on $`[0,\infty)`$ with $`g(0)=0`$ (p. 111).
* **Non-negative interest rate:** $`r\ge0`$, a hypothesis of Theorem 4.5.1 (p. 111). In the proof, (4.5.6) is obtained by taking $`\lambda=\frac{1}{1+r}`$ in (4.5.4), which holds for $`\lambda\in[0,1]`$; this choice of $`\lambda`$ lies in $`[0,1]`$ precisely because $`r\ge0`$. (This is our reading, not a statement of the book.)
* **Standing no-arbitrage condition:** $`0\lt d\lt1+r\lt u`$.
* **Puts:** the discounted intrinsic value of an American put is not a submartingale. If $`g^+(s)=(K-s)^+`$, then the Jensen inequality (4.5.5) still holds but (4.5.6) does not (p. 113).

## 5. Theorems and proof outline

**Theorem 4.5.1 (p. 111):** Consider an $`N`$-period binomial asset-pricing model with $`0\lt d\lt1+r\lt u`$ and $`r\ge0`$. In this model, consider an American derivative security with convex payoff function $`g(s)`$ satisfying $`g(0)=0`$. The value of this derivative security at time zero, $`V_0^A`$ of (4.5.2), is the same as the value $`V_0^E`$ of (4.5.3) of the European derivative security with payoff $`g(S_N)`$ at expiration $`N`$.

*Proof outline (pp. 112–113):*
1. Under these assumptions $`g`$ can take negative values, so the book introduces $`g^+(s)=\max\{g(s),0\}`$, which takes only nonnegative values, satisfies $`g^+(0)=0`$, and is convex because $`g`$ satisfies (4.5.1).
2. Taking $`s_1=s`$ and $`s_2=0`$ in the convexity inequality for $`g^+`$ gives (4.5.4).
3. Because $`\frac{1}{(1+r)^n}S_n`$ is a martingale under the risk-neutral probabilities, $`S_n=\tilde{\mathbb E}_n\big[\frac{1}{1+r}S_{n+1}\big]`$; the conditional Jensen's inequality of Theorem 2.3.2(v) of Chapter 2 then gives (4.5.5).
4. Taking $`\lambda=\frac{1}{1+r}`$ in (4.5.4) gives (4.5.6).
5. Putting (4.5.5) and (4.5.6) together gives $`g^+(S_n)\le\tilde{\mathbb E}_n\big[\frac{1}{1+r}g^+(S_{n+1})\big]`$; multiplying both sides by $`\frac{1}{(1+r)^n}`$ yields the submartingale property for the discounted intrinsic value process $`\frac{1}{(1+r)^n}g^+(S_n)`$.
6. Because this process is a submartingale, Theorem 4.3.3 implies (4.5.7) for every stopping time $`\tau\in\mathcal S_0`$.
7. Splitting on whether $`\tau\le N`$ or $`\tau=\infty`$, and using (4.5.7) for the last step, gives $`\tilde{\mathbb E}\big[\mathbb 1_{\{\tau\le N\}}\frac{1}{(1+r)^\tau}g(S_\tau)\big]\le V_0^E`$ for every $`\tau\in\mathcal S_0`$; hence $`V_0^A\le V_0^E`$. (The book's proof ends with this inequality and does not write out the reverse inequality $`V_0^A\ge V_0^E`$. This is our reading, not a statement of the book.)

## 6. Exercises in this section

Section 4.8 contains no exercise devoted to this section. Exercise 4.1(ii) (Section 4.2) asks for the time-zero price of an American call with intrinsic value $`(s-4)^+`$ in a three-period model with $`r=1/4`$.

## 7. Cross-references

* **Theorem 2.3.2(v) (Chapter 2, p. 34):** the conditional Jensen's inequality used to obtain (4.5.5).
* **Theorem 4.3.3 (Section 4.3, p. 100):** Optional sampling—Part II, used to obtain (4.5.7).
* **Theorem 2.4.7 (Chapter 2, p. 42):** the European risk-neutral pricing formula underlying $`V_0^E`$ in (4.5.3).
* **Definition 4.4.1 (Section 4.4, p. 101):** the American risk-neutral pricing formula underlying $`V_0^A`$ in (4.5.2).
* **Example 4.2.1 (Section 4.2, pp. 91–95):** the American put for which early exercise is optimal, cited at the start of Section 4.5 (p. 111).
