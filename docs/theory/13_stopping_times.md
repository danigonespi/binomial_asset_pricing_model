## 1. Concept and context

The time at which an American option should be exercised is generally random: it depends on the price movements of the underlying asset. In the two-period American put of Example 4.2.1 ($`S_0=4`$, $`u=2`$, $`d=1/2`$, $`r=1/4`$, strike $`5`$), if the first toss is $`T`$ the owner should exercise at time one; if the first toss is $`H`$ the put is out of the money and the owner should wait for the outcome of the second toss (p. 96). This exercise decision is captured by the rule $`\tau(HH)=\infty`$, $`\tau(HT)=2`$, $`\tau(TH)=1`$, $`\tau(TT)=1`$ (4.3.1) — a decision based only on the tosses observed so far. Contrast this with the rule $`\rho(HH)=0`$, $`\rho(HT)=0`$, $`\rho(TH)=1`$, $`\rho(TT)=2`$ (4.3.2), which an owner with foreknowledge of the coin tossing would rather use: with it she would exercise the put in the money regardless of the coin tossing. Because the decision whether to exercise at time zero under $`\rho`$ is based on the outcome of the first coin toss, $`\rho`$ cannot be implemented without "insider information" and is not a stopping time (p. 97).

## 2. Formal definitions

* **$`\tau`$**: a stopping time — an exercise rule that decides to stop based only on information available at the time of the decision.
* **Definition 4.3.1 (p. 97)**: in an $`N`$-period binomial model, a stopping time is a random variable $`\tau`$ that takes values $`0,1,\dots,N`$ or $`\infty`$ and satisfies the condition that if $`\tau(\omega_1\omega_2\dots\omega_n\omega_{n+1}\dots\omega_N)=n`$, then $`\tau(\omega_1\omega_2\dots\omega_n\omega_{n+1}'\dots\omega_N')=n`$ for all $`\omega_{n+1}'\dots\omega_N'`$ — i.e., if stopping occurs at time $`n`$, this decision is based only on the first $`n`$ coin tosses and not on the outcome of any subsequent toss.
* **$`n\wedge\tau`$**: the minimum of $`n`$ and $`\tau`$, the time index used to construct a stopped process (p. 98).
* **$`Y_{n\wedge\tau}`$ (stopped process)**: given a process $`Y_n`$ and a stopping time $`\tau`$, the process whose value at time $`n`$ is $`Y_{n\wedge\tau}`$. The process continues on past time $`\tau`$, but its value is frozen at time $`\tau`$; the book remarks that "frozen process" might be a better name, but the term stopped process is already in universal use (p. 98).

## 3. Key equations

```math
\tau(HH)=\infty,\ \ \tau(HT)=2,\ \ \tau(TH)=1,\ \ \tau(TT)=1 \quad \text{(4.3.1)}
```

```math
\rho(HH)=0,\ \ \rho(HT)=0,\ \ \rho(TH)=1,\ \ \rho(TT)=2 \quad \text{(4.3.2)}
```

*Equations stated in the exercises (Section 4.8):*

```math
Y(HH)=1,\ \ Y(HT)=1,\ \ Y(TH)=3,\ \ Y(TT)=4 \quad \text{(4.8.1)}
```

```math
\tilde{\mathbb E}\Big[\Big(\frac45\Big)^\rho Y\Big]=\frac14\Big[1+1+\frac45\cdot3+\frac{16}{25}\cdot4\Big]=1.74 \quad \text{(4.8.2)}
```

*Unnumbered:* the notation $`n\wedge\tau`$ for the minimum of $`n`$ and $`\tau`$, and every numeric value of the stopped processes worked out in the text of Section 4.3 (Figures 4.3.3–4.3.6, pp. 98–100; see Section 6 below), are given without an equation number.

## 4. Assumptions and domain of validity

* A stopping time takes values in $`\{0,1,\dots,N,\infty\}`$ (Definition 4.3.1, p. 97); on paths where $`\tau`$ takes the value $`\infty`$, the option should be allowed to expire without exercise (p. 96).
* **Non-anticipating condition:** if stopping occurs at time $`n`$, the decision is based only on the first $`n`$ coin tosses (p. 97). A rule that looks ahead — like $`\rho`$ — violates this and is not a stopping time.

## 5. Theorems and proof outline

**Theorem 4.3.2 (Optional sampling—Part I) (p. 99):** A martingale stopped at a stopping time is a martingale. A supermartingale (or submartingale) stopped at a stopping time is a supermartingale (or submartingale, respectively).

*Proof outline:* the book gives no proof here. It illustrates the first statement with the discounted stock price $`M_n=(4/5)^nS_n`$, a martingale under $`\tilde p=\tilde q=1/2`$, stopped at the stopping time $`\tau`$ of (4.3.1), which is still a martingale (Figures 4.3.4 and 4.3.5, pp. 99–100). The discounted American put price process stopped at $`\tau`$ (Figure 4.3.3) illustrates the second statement: the result is a martingale, which is of course still a supermartingale (p. 99). Finally, the book stops the discounted stock price $`M_n`$ at the random time $`\rho`$ of (4.3.2), which is not a stopping time, and shows that this destroys the martingale property: $`\rho`$ looks ahead and decides to stop if the stock price is about to go up, which introduces a downward bias in the discounted stock price (Figure 4.3.6, p. 100).

**Theorem 4.3.3 (Optional sampling—Part II) (p. 100):** Let $`X_n`$, $`n=0,1,\dots,N`$, be a submartingale, and let $`\tau`$ be a stopping time. Then $`\mathbb{E}X_{n\wedge\tau}\le\mathbb{E}X_n`$. If $`X_n`$ is a supermartingale, then $`\mathbb{E}X_{n\wedge\tau}\ge\mathbb{E}X_n`$; if $`X_n`$ is a martingale, then $`\mathbb{E}X_{n\wedge\tau}=\mathbb{E}X_n`$.

*Proof outline:* no proof is given. The book motivates the theorem by noting that a submartingale satisfies $`\mathbb{E}X_m\le\mathbb{E}X_n`$ whenever $`m\le n`$, and that this inequality still holds if $`m`$ is replaced by $`\tau\wedge n`$. It adds an explicit remark that the expectation is computed under the probabilities that make $`X_n`$ a submartingale (or supermartingale or martingale); in particular, if $`X_n`$ is a submartingale under the risk-neutral probabilities in a binomial model, the conclusion becomes $`\tilde{\mathbb{E}}X_{n\wedge\tau}\le\tilde{\mathbb{E}}X_n`$ (p. 100).

## 6. Exercises in this section

* **Worked illustrations in the text of Section 4.3, based on Example 4.2.1 (pp. 97–100):** The discounted stock price $`M_n=(4/5)^nS_n`$ of Figure 4.3.4 ($`M_0=4`$; $`M_1(H)=6.40`$, $`M_1(T)=1.60`$; $`M_2(HH)=10.24`$, $`M_2(HT)=M_2(TH)=2.56`$, $`M_2(TT)=0.64`$) is a martingale under $`\tilde p=\tilde q=1/2`$: at every node, the value is the average of the values at the two subsequent nodes. Stopped at the stopping time $`\tau`$ of (4.3.1) (Figure 4.3.5), it gives $`M_{0\wedge\tau}=4`$, $`M_{1\wedge\tau}(H)=6.40`$, $`M_{1\wedge\tau}(T)=1.60`$, $`M_{2\wedge\tau}(HH)=10.24`$, $`M_{2\wedge\tau}(HT)=2.56`$, $`M_{2\wedge\tau}(TH)=M_{2\wedge\tau}(TT)=1.60`$, and again the value at every node is the average of the values at the two subsequent nodes. Stopped at the random time $`\rho`$ of (4.3.2), which is not a stopping time (Figure 4.3.6), it gives $`M_{1\wedge\rho}(H)=4`$, $`M_{2\wedge\rho}(HH)=M_{2\wedge\rho}(HT)=4`$, $`M_{1\wedge\rho}(T)=1.60`$, $`M_{2\wedge\rho}(TH)=1.60`$, $`M_{2\wedge\rho}(TT)=0.64`$; the book states that this destroys the martingale property, because $`\rho`$ looks ahead and decides to stop if the stock price is about to go up, which introduces a downward bias (p. 100).

* **Stopped discounted American put price (pp. 97–99):** The discounted American put price process $`Y_n=(4/5)^nv_n(S_n)`$ of Figure 4.2.3 ($`Y_0=1.36`$; $`Y_1(H)=0.32`$, $`Y_1(T)=2.40`$; $`Y_2(HH)=0`$, $`Y_2(HT)=Y_2(TH)=0.64`$, $`Y_2(TT)=2.56`$) is a supermartingale but not a martingale under $`\tilde p=\tilde q=1/2`$, because $`2.40=Y_1(T)\gt\frac12Y_2(TH)+\frac12Y_2(TT)=\frac12\cdot0.64+\frac12\cdot2.56=1.60`$. Stopped at $`\tau`$ (Figure 4.3.3), it gives $`Y_{0\wedge\tau}=Y_0=1.36`$, $`Y_{1\wedge\tau}=Y_1`$, $`Y_{2\wedge\tau}(HH)=Y_2(HH)=0`$, $`Y_{2\wedge\tau}(HT)=Y_2(HT)=0.64`$, $`Y_{2\wedge\tau}(TH)=Y_{2\wedge\tau}(TT)=Y_1(T)=2.40`$, and the stopped process is a martingale; in particular $`2.40=Y_{1\wedge\tau}(T)=\frac12Y_{2\wedge\tau}(TH)+\frac12Y_{2\wedge\tau}(TT)=\frac12\cdot2.40+\frac12\cdot2.40`$ (p. 98). The book notes that this is true generally: under the risk-neutral probabilities a discounted American derivative security price process is a supermartingale, but if it is stopped at the optimal exercise time it becomes a martingale; if the owner permits a time to pass in which the supermartingale inequality is strict, she has failed to exercise optimally (p. 99).

* **Exercise 4.4 (p. 116):** Consider the American put of Example 4.2.1, which has strike price $`5`$. Suppose at time zero we sell this put to a purchaser who has inside information about the stock movements and uses the exercise rule $`\rho`$ of (4.3.2). In particular, if the first toss is going to result in $`H`$, the owner exercises at time zero, when the put has intrinsic value $`1`$; if the first toss results in $`T`$ and the second toss is going to result in $`H`$, the owner exercises at time one, when the put has intrinsic value $`3`$; if the first two tosses result in $`TT`$, the owner exercises at time two, when the intrinsic value is $`4`$. In summary, the owner of the put has the payoff random variable (4.8.1). The risk-neutral expected value of this payoff, discounted from the time of payment back to zero, is (4.8.2). The time-zero price of the put computed in Example 4.2.1 is only $`1.36`$. Do we need to charge the insider more than this amount if we are going to successfully hedge our short position after selling the put to her? Explain why or why not.

## 7. Cross-references

* **Definition 2.4.1 (Chapter 2, pp. 36–37):** the definitions of martingale, supermartingale, and submartingale to which the optional sampling theorems apply.
* **Theorem 4.2.2 and Example 4.2.1 (Section 4.2, pp. 91–95):** the non-path-dependent American put algorithm whose discounted price process $`Y_n=(1+r)^{-n}v_n(S_n)`$ is the supermartingale stopped in this section.
* **Theorem 4.4.5 (Section 4.4, p. 109):** the optimal exercise theorem, which shows that the stopping time $`\tau^*=\min\{n;V_n=G_n\}`$ attains the maximum in the American risk-neutral pricing formula at time zero; in Example 4.2.1 continued (Section 4.4) this maximum is attained by the stopping time (4.4.6), which coincides with $`\tau`$ of (4.3.1).
