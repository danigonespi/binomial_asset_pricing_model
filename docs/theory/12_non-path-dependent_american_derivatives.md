## 1. Concept and context

European options can be exercised only at the expiration date $`N`$; American options let the owner exercise at any time $`n`$ with $`0 \le n \le N`$; Bermudan options sit in between, permitting early exercise but only on a contractually specified finite subset of dates (p. 89). Because of this early exercise feature, an American option is at least as valuable as its European counterpart; the value of the early exercise feature is the so-called early exercise premium. This premium is zero for a call on a stock paying no dividend (American and European calls have the same price, proved later in Theorem 4.5.1), but it can be substantial for puts (p. 89). Section 4.2 develops the pricing algorithm for the simplest case: the payoff $`g(S_n)`$ depends only on the current stock price $`S_n`$, not on the path $`\omega_1\dots\omega_n`$ that produced it (p. 90). Because the stock price is Markov, the price at every time can be written as a function $`v_n(s)`$ of the current stock price alone (Theorem 2.5.8 of Chapter 2), exactly as in the European case — only the recursion itself changes (pp. 90–91).

## 2. Formal definitions

* **$`g(s)`$**: payoff function; the owner who exercises at time $`n`$ receives $`g(S_n)`$, the intrinsic value.
* **$`v_n(s)`$**: pricing function at time $`n`$; the derivative security's price process is $`V_n = v_n(S_n)`$.
* **$`X_n`$**: value at time $`n`$ of the seller's replicating (hedging) portfolio.
* **$`\Delta_n`$**: number of shares held in the replicating portfolio from time $`n`$ to $`n+1`$.
* **$`C_n`$**: nonnegative consumption (cash withdrawn) by the hedger at time $`n`$.
* **$`u,d,r`$**: up factor, down factor, per-period interest rate.
* **$`\tilde p,\tilde q`$**: risk-neutral probabilities, $`\tilde p=\frac{1+r-d}{u-d}`$, $`\tilde q=\frac{u-1-r}{u-d}`$.

## 3. Key equations

```math
v_N(s)=\max\{g(s),0\} \quad \text{(4.2.1)}
```

```math
v_n(s)=\frac{1}{1+r}\big[\tilde p\,v_{n+1}(us)+\tilde q\,v_{n+1}(ds)\big], \quad n=N-1,N-2,\dots,0 \quad \text{(4.2.2)}
```

```math
\Delta_n=\frac{v_{n+1}(uS_n)-v_{n+1}(dS_n)}{(u-d)S_n} \quad \text{(4.2.3)}
```

```math
X_n \ge g(S_n), \quad n=0,1,\dots,N \quad \text{(4.2.4)}
```

```math
v_N(s)=\max\{g(s),0\} \quad \text{(4.2.5)}
```

```math
v_n(s)=\max\Big\{g(s),\ \frac{1}{1+r}\big[\tilde p\,v_{n+1}(us)+\tilde q\,v_{n+1}(ds)\big]\Big\}, \quad n=N-1,N-2,\dots,0 \quad \text{(4.2.6)}
```

```math
\Delta_n=\frac{v_{n+1}(uS_n)-v_{n+1}(dS_n)}{(u-d)S_n} \quad \text{(4.2.7)}
```

```math
C_n=v_n(S_n)-\frac{1}{1+r}\big[\tilde p\,v_{n+1}(uS_n)+\tilde q\,v_{n+1}(dS_n)\big] \quad \text{(4.2.8)}
```

```math
X_{n+1}=\Delta_nS_{n+1}+(1+r)(X_n-C_n-\Delta_nS_n) \quad \text{(4.2.9)}
```

```math
X_n(\omega_1\dots\omega_n)=v_n(S_n(\omega_1\dots\omega_n)) \quad \text{(4.2.10)}
```

*Unnumbered formulas:* the risk-neutral probabilities $`\tilde p=\frac{1+r-d}{u-d}`$, $`\tilde q=\frac{u-1-r}{u-d}`$ are given right after (4.2.2) and restated in Theorem 4.2.2; the relation $`V_n=v_n(S_n)`$ appears right after (4.2.6); and the consumption non-negativity fact $`v_n(S_n)\ge\frac{1}{1+r}[\tilde p\,v_{n+1}(uS_n)+\tilde q\,v_{n+1}(dS_n)]`$ is stated right after Theorem 4.2.2, as a consequence of (4.2.6) (p. 95).

The formulas (4.2.1) and (4.2.5), and likewise (4.2.3) and (4.2.7), are identical. In the book, (4.2.1)–(4.2.3) belong to the review of the European algorithm (p. 90), (4.2.5)–(4.2.6) form the American algorithm (p. 91), and (4.2.7)–(4.2.10) appear in Theorem 4.2.2 (p. 95).

## 4. Assumptions and domain of validity

* **No-arbitrage condition:** $`0\lt d\lt1+r\lt u`$, guaranteeing $`0\lt\tilde p,\tilde q\lt1`$.
* **Path-independence:** the payoff $`g(S_n)`$ depends only on the current price $`S_n`$, not on any previous values of the stock price (p. 90) — this is what lets the price be written as a function $`v_n(s)`$ of a single state variable rather than of the full path.
* **Non-negativity of consumption:** $`C_n\ge0`$ for all $`n`$, which follows from (4.2.6) (p. 95).

## 5. Theorems and proof outline

**Theorem 4.2.2 (Replication of path-independent American derivatives) (p. 95):** Consider an $`N`$-period binomial asset-pricing model with $`0\lt d\lt1+r\lt u`$ and $`\tilde p=\frac{1+r-d}{u-d}`$, $`\tilde q=\frac{u-1-r}{u-d}`$. Let a payoff function $`g(s)`$ be given, and define recursively backward in time the sequence of functions $`v_N(s),v_{N-1}(s),\dots,v_0(s)`$ by (4.2.5), (4.2.6). Next define $`\Delta_n`$ and $`C_n`$ by (4.2.7) and (4.2.8), where $`n`$ ranges between $`0`$ and $`N-1`$. Then $`C_n\ge0`$ for all $`n`$, and if $`X_0=v_0(S_0)`$ with $`X_1,\dots,X_N`$ defined recursively forward in time by (4.2.9), then $`X_n(\omega_1\dots\omega_n)=v_n(S_n(\omega_1\dots\omega_n))`$ for all $`n`$ and all $`\omega_1\dots\omega_n`$ (4.2.10); in particular $`X_n\ge g(S_n)`$ for all $`n`$.

*Proof outline:* the book does not prove this theorem here. It states explicitly, right before the theorem, that it will prove the more general Theorems 4.4.3 and 4.4.4, which cover the case of path dependence as well as path independence, and therefore does not pause to prove Theorem 4.2.2 (p. 95). The book adds that (4.2.9) is the wealth equation (1.2.14) of Chapter 1 with the possibility of consumption included (p. 95).

## 6. Exercises in this section

* **Example 4.2.1 (two-period American put) (pp. 91–95):** In the two-period model of Figure 4.2.1 with $`S_0=4`$, $`u=2`$, $`d=1/2`$, $`r=1/4`$ (so $`\tilde p=\tilde q=1/2`$), consider an American put with strike price $`5`$, so $`g(s)=5-s`$. Terminal values: $`v_2(16)=0`$, $`v_2(4)=1`$, $`v_2(1)=4`$. At $`n=1`$: $`v_1(8)=\max\{(5-8),\ \frac25(0+1)\}=\max\{-3,0.40\}=0.40`$ and $`v_1(2)=\max\{(5-2),\ \frac25(1+4)\}=\max\{3,2\}=3`$ — here the discounted expectation of the time-two option price, $`\frac25(1+4)`$, is strictly smaller than the intrinsic value. At $`n=0`$: $`v_0(4)=\max\{(5-4),\ \frac25(0.40+3)\}=\max\{1,1.36\}=1.36`$. Replicating portfolio: $`\Delta_0=\frac{v_1(8)-v_1(2)}{8-2}=\frac{0.40-3}{8-2}=-0.43`$. If the first toss is a head, $`X_1(H)=0.40`$ and $`\Delta_1(H)=\frac{v_2(16)-v_2(4)}{16-4}=-\frac1{12}`$, which gives $`X_2(HH)=0=v_2(16)`$ and $`X_2(HT)=1=v_2(4)`$. If the first toss is a tail, $`X_1(T)=v_1(2)=3`$, but the risk-neutral pricing formula says that a hedge of the two possibilities at time two needs only $`\frac25\big(v_2(4)+v_2(1)\big)=2`$; the hedger may therefore consume $`1`$ and continue the hedge with the remaining $`2`$, taking $`\Delta_1(T)=\frac{v_2(4)-v_2(1)}{4-1}=-1`$. The book also notes that the discounted American put prices of Figure 4.2.3 constitute a supermartingale but not a martingale under $`\tilde p=\tilde q=1/2`$, because the inequality is strict at the time-one node corresponding to a tail on the first toss.

* **Exercise 4.1 (p. 115):** In the three-period model of Figure 1.2.2 of Chapter 1 ($`S_0=4`$, $`u=2`$, $`d=1/2`$), let the interest rate be $`r=1/4`$ so the risk-neutral probabilities are $`\tilde p=\tilde q=1/2`$.
1. Determine the price at time zero, denoted $`V_0^P`$, of the American put that expires at time three and has intrinsic value $`g_P(s)=(4-s)^+`$.
2. Determine the price at time zero, denoted $`V_0^C`$, of the American call that expires at time three and has intrinsic value $`g_C(s)=(s-4)^+`$.
3. Determine the price at time zero, denoted $`V_0^S`$, of the American straddle that expires at time three and has intrinsic value $`g_S(s)=g_P(s)+g_C(s)`$.
4. Explain why $`V_0^S \lt V_0^P+V_0^C`$.

* **Exercise 4.2 (p. 115):** In Example 4.2.1, we computed the time-zero value of the American put with strike price $`5`$ to be $`1.36`$. Consider an agent who borrows $`1.36`$ at time zero and buys the put. Explain how this agent can generate sufficient funds to pay off the loan (which grows by $`25\%`$ each period) by trading in the stock and money markets and optimally exercising the put.

## 7. Cross-references

* **Theorem 1.2.2 (Chapter 1, p. 12):** the multiperiod European replication algorithm; its wealth equation (1.2.14) (p. 11) is generalized by (4.2.9) through the nonnegative consumption process $`C_n`$.
* **Theorem 2.5.8 (Chapter 2, p. 52):** Markov pricing functions $`V_n=v_n(X_n)`$, the basis for representing the price as a function $`v_n(s)`$ of the current stock price alone.
* **Theorems 4.4.3 and 4.4.4 (Section 4.4, pp. 106–107):** the general path-dependent American pricing algorithm and replication theorem, which cover the path-independent case of Theorem 4.2.2 and supply the proof omitted here.
