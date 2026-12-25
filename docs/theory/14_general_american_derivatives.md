## 1. Concept and context

Section 4.2 restricted the payoff of an American derivative security to functions $`g(S_n)`$ depending only on the current stock price. Section 4.4 removes that restriction: the intrinsic value $`G_n`$ may now depend on the path $`\omega_1\dots\omega_n`$ (p. 101). To price such a security we must consider, from the owner's perspective, every possible exercise decision she could make from time $`n`$ onward — a stopping time in the set $`\mathcal S_n`$ of all stopping times taking values in $`\{n,n+1,\dots,N,\infty\}`$. The price $`V_n`$ is defined as the largest risk-neutral discounted expected payoff achievable over all such stopping times (p. 101).

## 2. Formal definitions

* **$`\mathcal S_n`$**: the set of all stopping times $`\tau`$ taking values in $`\{n,n+1,\dots,N,\infty\}`$; $`\mathcal S_0`$ contains every stopping time, and a stopping time in $`\mathcal S_N`$ can take only the values $`N`$ or $`\infty`$ (p. 101).
* **Definition 4.4.1 (p. 101)**: for each $`n=0,1,\dots,N`$, let $`G_n`$ be a random variable depending on the first $`n`$ coin tosses. An American derivative security with intrinsic value process $`G_n`$ is a contract that can be exercised at any time prior to and including time $`N`$ and, if exercised at time $`n`$, pays off $`G_n`$. Its price process $`V_n`$ is defined by the American risk-neutral pricing formula

```math
V_n=\max_{\tau\in\mathcal S_n}\tilde{\mathbb E}_n\Big[\mathbb 1_{\{\tau\le N\}}\Big(\frac1{1+r}\Big)^{\tau-n}G_\tau\Big], \quad n=0,1,\dots,N \quad \text{(4.4.1)}
```

## 3. Key equations

```math
V_N=\max\{G_N,0\} \quad \text{(4.4.2)}
```

```math
V_1(H)=\max_{\tau\in\mathcal S_1}\tilde{\mathbb E}_1\Big[\mathbb 1_{\{\tau\le2\}}\Big(\frac45\Big)^{\tau-1}G_\tau\Big](H) \quad \text{(4.4.3)}
```

```math
V_1(T)=\max_{\tau\in\mathcal S_1}\tilde{\mathbb E}_1\Big[\mathbb 1_{\{\tau\le2\}}\Big(\frac45\Big)^{\tau-1}G_\tau\Big](T) \quad \text{(4.4.4)}
```

```math
V_0=\max_{\tau\in\mathcal S_0}\tilde{\mathbb E}\Big[\mathbb 1_{\{\tau\le2\}}\Big(\frac45\Big)^\tau G_\tau\Big] \quad \text{(4.4.5)}
```

```math
\tau(HH)=\infty,\ \tau(HT)=2,\ \tau(TH)=\tau(TT)=1 \quad \text{(4.4.6)}
```

```math
V_0=\tfrac14\cdot0+\tfrac14\big(\tfrac45\big)^2G_2(HT)+\tfrac12\cdot\tfrac45\cdot G_1(T)=\tfrac14\cdot\tfrac{16}{25}\cdot1+\tfrac12\cdot\tfrac45\cdot3=1.36 \quad \text{(4.4.7)}
```

```math
V_{n+1}=\tilde{\mathbb E}_{n+1}\Big[\mathbb 1_{\{\tau^*\le N\}}\Big(\frac1{1+r}\Big)^{\tau^*-n-1}G_{\tau^*}\Big], \quad \tau^*\in\mathcal S_{n+1}\text{ attaining the maximum} \quad \text{(4.4.8)}
```

```math
V_n\ge\tilde{\mathbb E}_n\Big[\frac1{1+r}V_{n+1}\Big] \quad \text{(4.4.9)}
```

```math
V_N(\omega_1\dots\omega_N)=\max\{G_N(\omega_1\dots\omega_N),0\} \quad \text{(4.4.10)}
```

```math
V_n(\omega_1\dots\omega_n)=\max\Big\{G_n(\omega_1\dots\omega_n),\ \frac1{1+r}\big[\tilde pV_{n+1}(\omega_1\dots\omega_nH)+\tilde qV_{n+1}(\omega_1\dots\omega_nT)\big]\Big\}, \quad n=N-1,\dots,0 \quad \text{(4.4.11)}
```

```math
V_n(\omega_1\dots\omega_n)\ge\frac1{1+r}\big[\tilde pV_{n+1}(\omega_1\dots\omega_nH)+\tilde qV_{n+1}(\omega_1\dots\omega_nT)\big]=\tilde{\mathbb E}_n\Big[\frac1{1+r}V_{n+1}\Big](\omega_1\dots\omega_n) \quad \text{(4.4.12)}
```

```math
V_n(\omega_1\dots\omega_n)\ge\max\Big\{G_n(\omega_1\dots\omega_n),\ \frac1{1+r}\big[\tilde pV_{n+1}(\omega_1\dots\omega_nH)+\tilde qV_{n+1}(\omega_1\dots\omega_nT)\big]\Big\} \quad \text{(4.4.13)}
```

```math
\Delta_n(\omega_1\dots\omega_n)=\frac{V_{n+1}(\omega_1\dots\omega_nH)-V_{n+1}(\omega_1\dots\omega_nT)}{S_{n+1}(\omega_1\dots\omega_nH)-S_{n+1}(\omega_1\dots\omega_nT)} \quad \text{(4.4.14)}
```

```math
C_n(\omega_1\dots\omega_n)=V_n(\omega_1\dots\omega_n)-\frac1{1+r}\big[\tilde pV_{n+1}(\omega_1\dots\omega_nH)+\tilde qV_{n+1}(\omega_1\dots\omega_nT)\big] \quad \text{(4.4.15)}
```

```math
X_{n+1}=\Delta_nS_{n+1}+(1+r)(X_n-C_n-\Delta_nS_n) \quad \text{(4.4.16)}
```

```math
X_n(\omega_1\dots\omega_n)=V_n(\omega_1\dots\omega_n) \quad \text{(4.4.17)}
```

```math
X_{n+1}(\omega_1\dots\omega_nH)=V_{n+1}(\omega_1\dots\omega_nH) \quad \text{(4.4.18)}
```

```math
X_{n+1}(\omega_1\dots\omega_nT)=V_{n+1}(\omega_1\dots\omega_nT) \quad \text{(4.4.19)}
```

```math
V_n=\tilde{\mathbb E}_n\Big[\mathbb 1_{\{\tau^*\le N\}}\Big(\frac1{1+r}\Big)^{\tau^*-n}G_{\tau^*}\Big] \quad \text{(4.4.20)}
```

```math
\tau^*=\min\{n;V_n=G_n\} \quad \text{(4.4.21)}
```

```math
V_0=\tilde{\mathbb E}\Big[\mathbb 1_{\{\tau^*\le N\}}\Big(\frac1{1+r}\Big)^{\tau^*}G_{\tau^*}\Big] \quad \text{(4.4.22)}
```

```math
\Big(\frac1{1+r}\Big)^{n\wedge\tau^*}V_{n\wedge\tau^*} \quad \text{(4.4.23)}
```

```math
V_0=\tilde{\mathbb E}\Big[\Big(\frac1{1+r}\Big)^{N\wedge\tau^*}V_{N\wedge\tau^*}\Big]=\tilde{\mathbb E}\Big[\mathbb 1_{\{\tau^*\le N\}}\Big(\frac1{1+r}\Big)^{\tau^*}G_{\tau^*}\Big]+\tilde{\mathbb E}\Big[\mathbb 1_{\{\tau^*=\infty\}}\Big(\frac1{1+r}\Big)^NV_N\Big] \quad \text{(4.4.24)}
```

```math
V_0=\tilde{\mathbb E}\Big[\mathbb 1_{\{\tau^*\le N\}}\Big(\frac1{1+r}\Big)^{\tau^*}G_{\tau^*}\Big] \quad \text{(4.4.25)}
```

*Equations stated in the exercises (Section 4.8):*

```math
V_0=\max_{\tau\in\mathcal S_0,\ \tau\le N}\tilde{\mathbb E}\Big[\frac{1}{(1+r)^\tau}G_\tau\Big] \quad \text{(4.8.3)}
```

```math
V_0^{AP}\le K-S_0+V_0^{EC} \quad \text{(4.8.4)}
```

```math
\frac{K}{(1+r)^N}-S_0+V_0^{EC}\le V_0^{AP} \quad \text{(4.8.5)}
```

*Unnumbered:* (4.4.9) is the last line of a chain that starts from $`V_n\ge\tilde{\mathbb E}_n\big[\mathbb 1_{\{\tau^*\le N\}}\big(\frac1{1+r}\big)^{\tau^*-n}G_{\tau^*}\big]`$ and uses iterated conditioning; dividing both sides of (4.4.9) by $`(1+r)^n`$ gives the discounted supermartingale property $`\big(\frac1{1+r}\big)^nV_n\ge\tilde{\mathbb E}_n\big[\big(\frac1{1+r}\big)^{n+1}V_{n+1}\big]`$, with no number of its own (p. 105). The cash flows $`C_k=\mathbb 1_{\{\tau^*=k\}}G_k`$, $`k=n,n+1,\dots,N`$, introduced right after (4.4.20) to interpret it, are likewise unnumbered (p. 109).

## 4. Assumptions and domain of validity

* **No-arbitrage condition:** $`0\lt d\lt1+r\lt u`$, as always, giving $`0\lt\tilde p,\tilde q\lt1`$.
* **Adaptedness of $`G_n`$:** each $`G_n`$ depends only on the first $`n`$ coin tosses.
* **Stopping-time restriction:** the maximization in (4.4.1) ranges only over stopping times in $`\mathcal S_n`$; the exercise date may depend on the path of the stock price up to the exercise time but not beyond it (p. 101).

## 5. Theorems and proof outline

**Theorem 4.4.2 (p. 104):** the American derivative security price process given by Definition 4.4.1 has the following properties: (i) $`V_n\ge\max\{G_n,0\}`$ for all $`n`$; (ii) the discounted process $`\big(\frac1{1+r}\big)^nV_n`$ is a supermartingale; (iii) if $`Y_n`$ is another process satisfying $`Y_n\ge\max\{G_n,0\}`$ for all $`n`$ and for which $`\big(\frac1{1+r}\big)^nY_n`$ is a supermartingale, then $`Y_n\ge V_n`$ for all $`n`$. The book summarizes property (iii) by saying that $`V_n`$ is the *smallest* process satisfying (i) and (ii).

*Proof outline (pp. 104–106):*
1. **(i):** taking the stopping time in $`\mathcal S_n`$ that takes the value $`n`$ regardless of the coin tossing gives $`G_n`$ in (4.4.1), so $`V_n\ge G_n`$; taking the stopping time that takes the value $`\infty`$ gives $`0`$, so $`V_n\ge0`$.
2. **(ii):** suppose $`\tau^*\in\mathcal S_{n+1}`$ attains the maximum in the definition of $`V_{n+1}`$, so that (4.4.8) holds. Since $`\tau^*\in\mathcal S_n`$ also, (4.4.1) together with iterated conditioning gives (4.4.9). Dividing both sides by $`(1+r)^n`$ gives the supermartingale property for the discounted price process.
3. **(iii):** let $`Y_n`$ satisfy (i) and (ii), let $`n\le N`$ be given and let $`\tau\in\mathcal S_n`$. Because $`Y_k\ge\max\{G_k,0\}`$ for all $`k`$, $`\mathbb 1_{\{\tau\le N\}}G_\tau\le Y_{N\wedge\tau}`$. Theorem 4.3.2 (Optional sampling—Part I) and the supermartingale property of $`(1+r)^{-k}Y_k`$ then give $`\tilde{\mathbb E}_n\big[\mathbb 1_{\{\tau\le N\}}(1+r)^{-\tau}G_\tau\big]\le(1+r)^{-n}Y_n`$, the last step using that $`\tau\ge n`$ on every path. Multiplying by $`(1+r)^n`$ and maximizing over $`\tau\in\mathcal S_n`$ gives $`V_n\le Y_n`$.

**Theorem 4.4.3 (p. 106):** the price process of Definition 4.4.1 for a path-dependent derivative security is given by the American pricing algorithm (4.4.10), (4.4.11), for $`n=N-1,\dots,0`$.

*Proof outline (pp. 106–107):* the book shows that $`V_n`$ defined recursively by (4.4.10), (4.4.11) satisfies properties (i) and (ii) of Theorem 4.4.2 and is the smallest process with these properties; since, by Theorem 4.4.2, the process $`V_n`$ given by (4.4.1) is the smallest process with these properties, the two processes coincide. Property (i) follows by backward induction from (4.4.11) and the induction hypothesis $`V_{n+1}\ge\max\{G_{n+1},0\}`$. Property (ii) follows because (4.4.11) immediately gives (4.4.12); multiplying both sides by $`\frac{1}{(1+r)^n}`$ gives the supermartingale property. For minimality, again by backward induction: if $`V_{n+1}`$ is as small as possible, properties (i) and (ii) imply (4.4.13), and (4.4.11) defines $`V_n(\omega_1\dots\omega_n)`$ to be equal to the right-hand side of (4.4.13), so $`V_n`$ is as small as possible.

**Theorem 4.4.4 (Replication of path-dependent American derivatives) (p. 107):** Consider an $`N`$-period binomial asset-pricing model with $`0\lt d\lt1+r\lt u`$ and $`\tilde p=\frac{1+r-d}{u-d}`$, $`\tilde q=\frac{u-1-r}{u-d}`$. For each $`n=0,1,\dots,N`$, let $`G_n`$ be a random variable depending on the first $`n`$ coin tosses. With $`V_n`$ given by Definition 4.4.1, define $`\Delta_n`$ and $`C_n`$ by (4.4.14), (4.4.15), where $`n`$ ranges between $`0`$ and $`N-1`$. Then $`C_n\ge0`$ for all $`n`$. If $`X_0=V_0`$ and $`X_1,\dots,X_N`$ are defined recursively forward in time by (4.4.16), then (4.4.17) holds for all $`n`$ and all $`\omega_1\dots\omega_n`$; in particular, $`X_n\ge G_n`$ for all $`n`$.

*Proof outline (p. 108):* the nonnegativity of $`C_n`$ is a consequence of property (ii) of Theorem 4.4.2 or, equivalently, of (4.4.12). Equation (4.4.17) is proved by induction on $`n`$, exactly as in the proof of Theorem 2.4.8 of Chapter 2: assuming $`X_n=V_n`$, substituting the wealth equation (4.4.16), the definitions (4.4.14) of $`\Delta_n`$ and (4.4.15) of $`C_n`$, and simplifying yields (4.4.18); the proof of (4.4.19) is analogous. The final claim $`X_n\ge G_n`$ follows from (4.4.17) and property (i) of Theorem 4.4.2.

**Theorem 4.4.5 (Optimal exercise) (p. 109):** the stopping time $`\tau^*`$ of (4.4.21) maximizes the right-hand side of (4.4.1) when $`n=0`$, i.e., (4.4.22) holds.

*Proof outline (p. 110):* the stopped process (4.4.23) is a martingale under the risk-neutral probability measure, as a consequence of (4.4.11): on paths along which $`\tau^*\ge n+1`$, $`V_n\gt G_n`$ and (4.4.11) gives the martingale property; on paths along which $`\tau^*\le n`$, the process is already frozen at time $`\tau^*`$. Applying the martingale property between times $`0`$ and $`N`$ gives (4.4.24). On paths for which $`\tau^*=\infty`$, $`V_N\gt G_N`$, which by (4.4.10) can happen only if $`G_N\lt0`$ and $`V_N=0`$; hence $`\mathbb 1_{\{\tau^*=\infty\}}V_N=0`$ and (4.4.24) simplifies to (4.4.25), which is (4.4.22).

## 6. Exercises in this section

* **Example 4.2.1 continued (pp. 102–103):** the two-period American put ($`N=2`$, $`S_0=4`$, $`u=2`$, $`d=1/2`$, $`r=1/4`$, strike $`5`$) is reworked directly from Definition 4.4.1 rather than from the Section 4.2 algorithm. Intrinsic values (Figure 4.4.1): $`G_0=1`$, $`G_1(H)=-3`$, $`G_1(T)=3`$, $`G_2(HH)=-11`$, $`G_2(HT)=G_2(TH)=1`$, $`G_2(TT)=4`$. Equation (4.4.2) becomes $`V_2(HH)=0`$, $`V_2(HT)=V_2(TH)=1`$, $`V_2(TT)=4`$. By (4.4.3), $`V_1(H)=0.40`$, attained by $`\tau(HH)=\infty`$, $`\tau(HT)=2`$ (do not exercise in the case of $`HH`$; exercise at time two in the case of $`HT`$). (The book prints "exercise at time one in the case of $`HT`$" next to $`\tau(HT)=2`$; the following sentence of the book, which says that the decision whether or not to exercise at time two is based on the information available at time two, confirms that time two is meant. This correction is our reading, not one stated in the book.) By (4.4.4), $`V_1(T)=3`$, attained by $`\tau(TH)=\tau(TT)=1`$. By (4.4.5), $`V_0=1.36`$ (4.4.7), attained by the stopping time (4.4.6). These prices (Figure 4.4.2) agree with those of Figure 4.2.2; the two are related by $`V_n=v_n(S_n)`$ (p. 103).

* **Exercise 4.3 (pp. 115–116):** In the three-period model of Figure 1.2.2 of Chapter 1, let the interest rate be $`r=1/4`$ so the risk-neutral probabilities are $`\tilde p=\tilde q=1/2`$. Find the time-zero price and optimal exercise policy (optimal stopping time) for the path-dependent American derivative security whose intrinsic value at each time $`n`$, $`n=0,1,2,3`$, is $`\big(4-\frac1{n+1}\sum_{j=0}^nS_j\big)^+`$. This intrinsic value is a put on the average stock price between time zero and time $`n`$.

* **Exercise 4.5 (p. 116):** In equation (4.4.5), the maximum is computed over all stopping times in $`\mathcal S_0`$. List all the stopping times in $`\mathcal S_0`$ (there are $`26`$), and from among them, list the stopping times that never exercise when the option is out of the money (there are $`11`$). For each stopping time $`\tau`$ in the latter set, compute $`\tilde{\mathbb E}\big[\mathbb 1_{\{\tau\le2\}}(4/5)^\tau G_\tau\big]`$. Verify that the largest value for this quantity is given by the stopping time of (4.4.6), the one that makes this quantity equal to the $`1.36`$ computed in (4.4.7).

* **Exercise 4.6 (Estimating American put prices) (pp. 116–117):** For each $`n`$, where $`n=0,1,\dots,N`$, let $`G_n`$ be a random variable depending on the first $`n`$ coin tosses. The time-zero value of a derivative security that can be exercised at any time $`n\le N`$ for payoff $`G_n`$ but must be exercised at time $`N`$ if it has not been exercised before that time is (4.8.3). In contrast to equation (4.4.1) in Definition 4.4.1 for American derivative securities, here only stopping times that take one of the values $`0,1,\dots,N`$ and not the value $`\infty`$ are considered.
1. Consider $`G_n=K-S_n`$, the derivative security that permits its owner to sell one share of stock for payment $`K`$ at any time up to and including $`N`$, but if the owner does not sell by time $`N`$, then she must do so at time $`N`$. Show that the optimal exercise policy is to sell the stock at time zero and that the value of this derivative security is $`K-S_0`$.
2. Explain why a portfolio that holds the derivative security in (i) and a European call with strike $`K`$ and expiration time $`N`$ is at least as valuable as an American put struck at $`K`$ with expiration time $`N`$. Denote the time-zero value of the European call by $`V_0^{EC}`$ and the time-zero value of the American put by $`V_0^{AP}`$. Conclude that the upper bound (4.8.4) on $`V_0^{AP}`$ holds.
3. Use put-call parity (Exercise 2.11 of Chapter 2) to derive the lower bound (4.8.5) on $`V_0^{AP}`$.

* **Exercise 4.7 (p. 117):** For the class of derivative securities described in Exercise 4.6 whose time-zero price is given by (4.8.3), let $`G_n=S_n-K`$. This derivative security permits its owner to buy one share of stock in exchange for a payment of $`K`$ at any time up to the expiration time $`N`$. If the purchase has not been made at time $`N`$, it must be made then. Determine the time-zero value and optimal exercise policy for this derivative security.

## 7. Cross-references

* **Theorem 4.2.2 and the American algorithm (4.2.5)–(4.2.6) (Section 4.2, pp. 91–95):** Theorem 4.4.3 generalizes the algorithm (4.2.5)–(4.2.6) to path-dependent securities (p. 106), and Theorem 4.4.4 is the generalization of Theorem 4.2.2 to the path-dependent case (p. 107).
* **Theorem 2.4.8 (Chapter 2, pp. 42–43):** cash flow valuation; the book uses it to interpret (4.4.20) as the value of the cash flows $`C_n,\dots,C_N`$ (p. 109), and the proof of Theorem 4.4.4 follows its proof (p. 108).
* **Definition 4.3.1 and Theorem 4.3.2 (Section 4.3, pp. 97–99):** the stopping times over which (4.4.1) maximizes, and the optional sampling theorem used in the proof of Theorem 4.4.2(iii); the proof of Theorem 4.4.5 works with the stopped process (4.4.23).
* **Theorem 4.5.1 (Section 4.5, p. 111):** for convex payoffs $`g`$ with $`g(0)=0`$, such as a call, the American and European time-zero prices coincide; Section 4.1 presents it as a consequence of the general theory of this section (p. 90).
