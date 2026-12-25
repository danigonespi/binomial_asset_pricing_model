## 1. Concept and context

A perpetual derivative security has no expiration date. It is not a traded instrument but a mathematical concept that serves as a bridge between the discrete-time American pricing and hedging discussion of Chapter 4 and the continuous-time analysis for American derivative securities in Chapter 8 of Volume II. Because there is no expiration, the book considers it reasonable to expect the value of the perpetual put to depend only on the stock price, not on time, and likewise the optimal exercise policy (Section 5.4, p. 129). Shreve works out a specific example: a binomial model with $`u=2`$, $`d=1/2`$, $`r=1/4`$ (so $`\tilde p=\tilde q=1/2`$ by Eq. 1.1.8 of Chapter 1) and a perpetual American put struck at $`K=4`$.

## 2. Formal definitions

* **$`S_n=S_0\cdot2^{M_n}`$**: the stock price process of the example, where $`M_n`$ is the symmetric random walk under $`\tilde{\mathbb P}`$ (Eq. 5.4.1).
* **$`\tau_{-m}`$**: the exercise policy of exercising the first time the random walk falls to level $`-m`$, i.e. (with $`S_0=4`$) the first time the stock price falls to $`4\cdot2^{-m}`$ (p. 130).
* **$`v(2^j)`$ / $`v(s)`$**: the time-independent value of the perpetual American put when the stock price is on the lattice $`s=2^j`$, $`j\in\mathbb Z`$ (p. 131).
* Three properties analogous to Theorem 4.4.2 of Chapter 4, verified for $`v(S_n)`$: (i) dominance, $`v(S_n)\ge(4-S_n)^+`$; (ii) the discounted process $`(4/5)^nv(S_n)`$ is a supermartingale under $`\tilde{\mathbb P}`$; (iii) minimality, $`v(S_n)`$ is the smallest process satisfying (i) and (ii): if $`Y_n\ge(4-S_n)^+`$ for all $`n`$ and $`(4/5)^nY_n`$ is a supermartingale, then $`v(S_n)\le Y_n`$ (pp. 132–134).
* Their lattice restatement: (i)' $`v(s)\ge(4-s)^+`$; (ii)' $`v(s)\ge\frac45\left[\frac12v(2s)+\frac12v(s/2)\right]`$; (iii)' $`v(s)`$ is the smallest function satisfying (i)' and (ii)'; (iv)' for every $`s=2^j`$, equality holds in either (i)' or (ii)' (p. 135).
* **Perpetual American call**: the analogous contract with intrinsic value $`g(s)=s-K`$, $`K\gt0`$; the purpose of Exercise 5.8 is to show that its value is always the price of the underlying stock, $`v(s)=s`$, and that there is no optimal exercise time (Exercise 5.8, p. 141).

## 3. Key equations

```math
S_n = S_0\cdot2^{M_n} \quad \text{(5.4.1)}
```

```math
V^{(\tau_{-m})} = \tilde{\mathbb E}\left[\left(\frac{1}{1+r}\right)^{\tau_{-m}}(K-S_{\tau_{-m}})\right] = 4(1-2^{-m})\,\tilde{\mathbb E}\left[\left(\frac45\right)^{\tau_{-m}}\right] \quad \text{(5.4.2)}
```

```math
V^{(\tau_{-m})} = 4(1-2^{-m})\left(\frac12\right)^m, \quad m=1,2,\dots \quad \text{(5.4.3)}
```

```math
v(2^j) = 4-2^j, \quad j=1,0,-1,-2,\dots \quad \text{(5.4.4)}
```

```math
v(2^j) = \tilde{\mathbb E}\left[\left(\frac45\right)^{\tau_{-(j-1)}}(4-S_{\tau_{-(j-1)}})\right] = 2\left(\frac12\right)^{j-1} = \frac{4}{2^j}, \quad j=2,3,4,\dots \quad \text{(5.4.5)}
```

```math
v(2^j) = \begin{cases} 4-2^j, & \text{if } j\le1, \\ \dfrac{4}{2^j}, & \text{if } j\ge1 \end{cases} \quad \text{(5.4.6)}
```

```math
\tilde{\mathbb E}\left[\left(\frac45\right)^{n+1}v(S_{n+1})\right] = \left(\frac45\right)^n v(S_n) \quad \text{(5.4.7)}
```

(The book prints $`\tilde{\mathbb E}`$ without the subscript $`n`$ in (5.4.7) and in the boundary computation at $`S_n=2`$ on p. 133, whereas the same computation for $`j\le0`$ on p. 132 uses $`\tilde{\mathbb E}_n`$. Since the right-hand side $`\left(\frac45\right)^nv(S_n)`$ is random and the computation conditions on $`S_n=2^j`$, the conditional expectation $`\tilde{\mathbb E}_n`$ is meant; Section 5 below writes $`\tilde{\mathbb E}_n`$. This correction is our reading, not one stated in the book.)

```math
v(S_n) = \tilde{\mathbb E}_n\left[\left(\frac45\right)^{\tau-n}(4-S_\tau)\right] = \tilde{\mathbb E}_n\left[\left(\frac45\right)^{\tau-n}(4-S_\tau)^+\right] \quad \text{(5.4.8)}
```

```math
\left(\frac45\right)^n Y_n = \left(\frac45\right)^{\tau\wedge n}Y_{\tau\wedge n} \;\ge\; \tilde{\mathbb E}_n\left[\left(\frac45\right)^{\tau\wedge k}Y_{\tau\wedge k}\right] \;\ge\; \tilde{\mathbb E}_n\left[\left(\frac45\right)^{\tau\wedge k}(4-S_{\tau\wedge k})^+\right] \quad \text{(5.4.9)}
```

```math
Y_n \ge \tilde{\mathbb E}_n\left[\left(\frac45\right)^{\tau-n}(4-S_\tau)^+\right] \quad \text{(5.4.10)}
```

```math
v(s) = \begin{cases} 4-s & \text{if } s\le2, \\ \dfrac4s & \text{if } s\ge4 \end{cases} \quad \text{(5.4.11)}
```

```math
v(s) = \max\left\{(4-s)^+,\; \frac45\left[\frac12v(2s)+\frac12v\left(\frac s2\right)\right]\right\} \quad \text{(5.4.12)}
```

```math
v(s) = \max\left\{4-s,\; \frac45\left[\frac12v(2s)+\frac12v\left(\frac s2\right)\right]\right\} \quad \text{(5.4.13)}
```

```math
w(s) = \frac4s \quad \text{for all } s=2^j \quad \text{(5.4.14)}
```

```math
\lim_{s\downarrow0}v(s)=4, \quad \lim_{s\to\infty}v(s)=0 \quad \text{(5.4.15)}
```

```math
v(s) = \max\left\{g(s),\; \frac{1}{1+r}\big[\tilde p\,v(us)+\tilde q\,v(ds)\big]\right\} \quad \text{(5.4.16)}
```

```math
\lim_{s\downarrow0}v(s)=K, \quad \lim_{s\to\infty}v(s)=0 \quad \text{(5.4.17)}
```

```math
\lim_{s\downarrow0}v(s)=0, \quad \lim_{s\to\infty}\frac{v(s)}{s}=1 \quad \text{(5.4.18)}
```

*Unnumbered formulas worked out in the text:* the evaluation of Theorem 5.2.3 at $`\alpha=4/5`$, $`\frac{1-\sqrt{1-\alpha^2}}{\alpha}=\frac54\left(1-\sqrt{1-(4/5)^2}\right)=\frac12`$ (p. 130); the resulting policy values $`V^{(\tau_{-1})}=1`$, $`V^{(\tau_{-2})}=3/4`$, $`V^{(\tau_{-3})}=7/16`$ (p. 130); the strict supermartingale computation in the exercise region $`j\le0`$, $`\tilde{\mathbb E}_n[(4/5)^{n+1}v(S_{n+1})]=(4/5)^n\left[\frac{16}5-2^j\right]\lt(4/5)^n(4-2^j)`$ (p. 132); and the boundary computation at $`S_n=2`$ ($`j=1`$), $`\tilde{\mathbb E}[(4/5)^{n+1}v(S_{n+1})]=(4/5)^n\left[\frac25\cdot1+\frac25\cdot3\right]\lt(4/5)^n\cdot2`$ (p. 133; printed with $`\tilde{\mathbb E}`$, see the note on (5.4.7)).

*Equations numbered in the exercises (Section 5.7):* the book numbers them inside the exercise statements, where they are also quoted in Section 6 below. Eq. (5.7.3) is transcribed as printed; see the note in Exercise 5.7.

```math
c(s) = v(s) - \frac45\left[\frac12v(2s)+v\left(\frac s2\right)\right] \quad \text{(5.7.3)}
```

```math
\delta(s) = \frac{v(2s)-v\left(\frac s2\right)}{2s-\frac s2} \quad \text{(5.7.4)}
```

```math
v(s) = \frac25v(2s)+\frac25v\left(\frac s2\right) \quad \text{(5.7.5)}
```

```math
v(s) = As+\frac Bs \quad \text{(5.7.6)}
```

```math
v_B(s) = \begin{cases} 4-s, & \text{if } s\le s_B, \\ \dfrac Bs, & \text{if } s\ge s_B \end{cases} \quad \text{(5.7.7)}
```

## 4. Assumptions and domain of validity

* Standing no-arbitrage condition $`0\lt d\lt1+r\lt u`$; in the example, $`u=2,d=1/2,r=1/4`$, giving $`\tilde p=\tilde q=1/2`$.
* Stock prices are restricted to the lattice $`s=2^j`$, $`j\in\mathbb Z`$: if $`S_0`$ is of this form, every subsequent price is too (p. 131).
* Because the derivative has no expiration, the book considers it reasonable to expect $`v`$ and the optimal exercise policy to depend only on the stock price, not on time (p. 129); the rest of Section 5.4 works with functions of $`s`$ alone.
* The value $`v(s)`$ must satisfy the Bellman equation (5.4.13), but other functions satisfy it too, e.g. $`w(s)=4/s`$ for all $`s=2^j`$ (Eq. 5.4.14). The function sought is the smallest solution of (5.4.13) (see (iii)'), and boundary conditions can be used to rule out some of the extraneous solutions; the first condition in (5.4.15) rules out $`w`$ (p. 136). In general, for a put ($`g(s)=K-s`$) the value should satisfy (5.4.17), and for a call it should satisfy (5.4.18) (p. 136). (The book introduces (5.4.18) with "If $`g(s)=K-s`$, so we are pricing a call with strike price $`K`$"; the intrinsic value of a call is $`g(s)=s-K`$, as in Exercise 5.8, so $`K-s`$ there is almost certainly a typographical erratum for $`s-K`$. This correction is our reading, not one stated in the book.) The Summary adds that in discrete time one must use both the boundary conditions and a careful consideration of the nature of the lattice of possible stock prices to rule out the extraneous solutions (Section 5.5, p. 138).

## 5. Theorems and proof outline

This section verifies no separately numbered theorem; it checks that $`v(2^j)`$ of (5.4.6) satisfies the three properties analogous to Theorem 4.4.2 of Chapter 4, then derives the Bellman equation from them.

*Verification of property (i) (dominance):*

1. For $`j\le1`$ and $`S_n=2^j`$, (5.4.6) gives $`v(S_n)=4-S_n\ge(4-S_n)^+`$ immediately.
2. For $`j\ge2`$ and $`S_n=2^j`$, $`v(S_n)=4/2^j\ge0=(4-S_n)^+`$.

*Verification of property (ii) (discounted supermartingale):*

1. Exercise region ($`j\le0`$): direct computation gives $`\tilde{\mathbb E}_n\left[(4/5)^{n+1}v(S_{n+1})\right]=(4/5)^n\left[\frac{16}5-2^j\right]\lt(4/5)^n(4-2^j)=(4/5)^nv(S_n)`$, a strict supermartingale.
2. No-exercise region ($`j\ge2`$): (5.4.7) gives $`\tilde{\mathbb E}_n\left[(4/5)^{n+1}v(S_{n+1})\right]=(4/5)^n\left[\frac{4}{5\cdot2^j}+\frac{16}{5\cdot2^j}\right]=(4/5)^n\frac{4}{2^j}=(4/5)^nv(S_n)`$, a martingale (the book prints $`\tilde{\mathbb E}`$ here; see the note on (5.4.7)).
3. Boundary ($`j=1`$, $`S_n=2`$): $`\tilde{\mathbb E}_n\left[(4/5)^{n+1}v(S_{n+1})\right]=(4/5)^n\left[\frac25v(4)+\frac25v(1)\right]=(4/5)^n\left[\frac25\cdot1+\frac25\cdot3\right]\lt(4/5)^n\cdot2=(4/5)^nv(S_n)`$, again strict (printed with $`\tilde{\mathbb E}`$; see the note on (5.4.7)).

*Verification of property (iii) (minimality, via optional sampling):*

1. Let $`Y_n`$ satisfy $`Y_n\ge(4-S_n)^+`$ for all $`n`$, and suppose $`(4/5)^nY_n`$ is a supermartingale under $`\tilde{\mathbb P}`$.
2. Fix $`n`$. If $`S_n\le2`$, (5.4.6) and the dominance of $`Y_n`$ give $`v(S_n)=4-S_n\le Y_n`$.
3. If $`S_n=2^j`$ for $`j\ge2`$, let $`\tau`$ be the first time after $`n`$ that the stock price falls to 2. Starting (5.4.5) at time $`n`$ instead of time 0 gives $`v(S_n)=\tilde{\mathbb E}_n[(4/5)^{\tau-n}(4-S_\tau)]=\tilde{\mathbb E}_n[(4/5)^{\tau-n}(4-S_\tau)^+]`$ (Eq. 5.4.8), since $`4-S_\tau=2\gt0`$.
4. By the supermartingale property of $`(4/5)^nY_n`$, the Optional Sampling Theorem 4.3.2 of Chapter 4, and $`Y_n\ge(4-S_n)^+`$, for every $`k\ge n`$: $`(4/5)^nY_n=(4/5)^{\tau\wedge n}Y_{\tau\wedge n}\ge\tilde{\mathbb E}_n[(4/5)^{\tau\wedge k}Y_{\tau\wedge k}]\ge\tilde{\mathbb E}_n[(4/5)^{\tau\wedge k}(4-S_{\tau\wedge k})^+]`$ (Eq. 5.4.9).
5. Letting $`k\to\infty`$ and dividing by $`(4/5)^n`$ gives $`Y_n\ge\tilde{\mathbb E}_n[(4/5)^{\tau-n}(4-S_\tau)^+]`$ (Eq. 5.4.10).
6. Combining (5.4.8) and (5.4.10), $`v(S_n)\le Y_n`$.

*Derivation of the Bellman equation:*

1. The lattice properties (i)', (ii)', (iv)' say $`v(s)=(4-s)^+`$ where (i)' holds with equality ($`s\le2`$), and $`v(s)=\frac45\left[\frac12v(2s)+\frac12v(s/2)\right]`$ where (ii)' holds with equality ($`s\ge4`$); because of (iii)', strict inequality cannot hold in both (p. 135).
2. Combining both cases gives the Bellman equation (5.4.12). For $`s\gt4`$, which makes $`4-s`$ negative, $`v(s)`$ equals the continuation term, so it does not matter whether $`(4-s)^+`$ or $`4-s`$ is written; for $`s\le4`$ the two are the same. This gives the simpler form (5.4.13) (p. 135).
3. The general perpetual Bellman equation for an arbitrary intrinsic value $`g(s)`$ is (5.4.16), the same as Eq. (4.2.6) of Chapter 4 except that the price of a perpetual security does not depend on time, so $`v(s)`$ replaces $`v_n(s)`$ and $`v_{n+1}(s)`$ (p. 136).

## 6. Exercises in this section

* **Exercise 5.6 (p. 140):** The value of the perpetual American put in Section 5.4 is the limit as $`n\to\infty`$ of the value of an American put with the same strike price 4 that expires at time $`n`$. When the initial stock price is $`S_0=4`$, the value of the perpetual American put is 1 (see (5.4.6) with $`j=2`$). Show that the value of an American put in the same model when the initial stock price is $`S_0=4`$ is 0.80 if the put expires at time 1, 0.928 if the put expires at time 3, and 0.96896 if the put expires at time 5.

* **Exercise 5.7 (Hedging a short position in the perpetual American put) (pp. 140–141):** Suppose you have sold the perpetual American put of Section 5.4 and are hedging the short position in this put. Suppose that at the current time the stock price is $`s`$ and the value of your hedging portfolio is $`v(s)`$. Your hedge is to first consume the amount $`c(s)=v(s)-\frac45\left[\frac12v(2s)+v\left(\frac s2\right)\right]`$ (Eq. 5.7.3) and then take a position $`\delta(s)=\frac{v(2s)-v(s/2)}{2s-s/2}`$ (Eq. 5.7.4) in the stock. (See Theorem 4.2.2 of Chapter 4. The processes $`C_n`$ and $`\Delta_n`$ in that theorem are obtained by replacing the dummy variable $`s`$ by the stock price $`S_n`$ in (5.7.3) and (5.7.4); i.e., $`C_n=c(S_n)`$ and $`\Delta_n=\delta(S_n)`$.) If you hedge this way, then regardless of whether the stock goes up or down on the next step, the value of your hedging portfolio should agree with the value of the perpetual American put. (The book prints (5.7.3) as transcribed here, with the coefficient $`\frac12`$ on the first term of the bracket only. Eq. (4.2.8) of Theorem 4.2.2, which this exercise cites, defines the amount consumed as $`C_n=v_n(S_n)-\frac{1}{1+r}\big[\tilde p\,v_{n+1}(uS_n)+\tilde q\,v_{n+1}(dS_n)\big]`$ (p. 95); with $`\frac{1}{1+r}=\frac45`$ and $`\tilde p=\tilde q=\frac12`$ the coefficient $`\frac12`$ belongs on both terms, $`c(s)=v(s)-\frac45\left[\frac12v(2s)+\frac12v\left(\frac s2\right)\right]`$, which is also the continuation value in (5.4.12) and (5.4.13). The missing $`\frac12`$ on the second term is almost certainly a typographical erratum. This correction is our reading, not one stated in the book.)
1. Compute $`c(s)`$ when $`s=2^j`$ for the three cases $`j\le0`$, $`j=1`$, and $`j\ge2`$.
2. Compute $`\delta(s)`$ when $`s=2^j`$ for the three cases $`j\le0`$, $`j=1`$, and $`j\ge2`$.
3. Verify in each of the three cases $`s=2^j`$ for $`j\le0`$, $`j=1`$, and $`j\ge2`$ that the hedge works (i.e., regardless of whether the stock goes up or down, the value of your hedging portfolio at the next time is equal to the value of the perpetual American put at that time).

* **Exercise 5.8 (Perpetual American call) (p. 141):** Like the perpetual American put of Section 5.4, the perpetual American call has no expiration. Consider a binomial model with up factor $`u`$, down factor $`d`$, and interest rate $`r`$ that satisfies the no-arbitrage condition $`0\lt d\lt1+r\lt u`$, with the risk-neutral probabilities $`\tilde p=\frac{1+r-d}{u-d}`$, $`\tilde q=\frac{u-1-r}{u-d}`$. The intrinsic value of the perpetual American call is $`g(s)=s-K`$, where $`K\gt0`$ is the strike price. The purpose of this exercise is to show that the value of the call is always the price of the underlying stock, and there is no optimal exercise time.
1. Let $`v(s)=s`$. Show that $`v(S_n)`$ is always at least as large as the intrinsic value $`g(S_n)`$ of the call and $`\left(\frac{1}{1+r}\right)^nv(S_n)`$ is a supermartingale under the risk-neutral probabilities. In fact, $`\left(\frac{1}{1+r}\right)^nv(S_n)`$ is a supermartingale. These are the analogues of properties (i) and (ii) for the perpetual American put of Section 5.4. (The book prints "supermartingale" in both sentences; the "In fact" sentence is almost certainly meant to state the stronger property that $`\left(\frac{1}{1+r}\right)^nv(S_n)`$ is a martingale. This correction is our reading, not one stated in the book.)
2. To show that $`v(s)=s`$ is not too large to be the value of the perpetual American call, we must find a good policy for the purchaser of the call. Show that if the purchaser of the call exercises at time $`n`$, regardless of the stock price at that time, then the discounted risk-neutral expectation of her payoff is $`S_0-\frac{K}{(1+r)^n}`$. Because this is true for every $`n`$, and $`\lim_{n\to\infty}\left[S_0-\frac{K}{(1+r)^n}\right]=S_0`$, the value of the call at time zero must be at least $`S_0`$. (The same is true at all other times; the value of the call is at least as great as the current stock price.)
3. In place of (i) and (ii) above, we could verify that $`v(s)=s`$ is the value of the perpetual American call by checking that this function satisfies the equation (5.4.16) and boundary conditions (5.4.18). Do this verification.
4. Show that there is no optimal time to exercise the perpetual American call.

* **Exercise 5.9 (pp. 141–142):** (Provided by Irene Villegas.) Here is a method for solving equation (5.4.13) for the value of the perpetual American put in Section 5.4.
1. We first determine $`v(s)`$ for large values of $`s`$. When $`s`$ is large, it is not optimal to exercise the put, so the maximum in (5.4.13) is given by the second term, $`\frac45\left[\frac12v(2s)+\frac12v\left(\frac s2\right)\right]=\frac25v(2s)+\frac25v\left(\frac s2\right)`$. We thus seek solutions to the equation $`v(s)=\frac25v(2s)+\frac25v\left(\frac s2\right)`$ (Eq. 5.7.5). All such solutions are of the form $`s^p`$ for some constant $`p`$ or linear combinations of functions of this form. Substitute $`s^p`$ into (5.7.5), obtain a quadratic equation for $`2^p`$, and solve to obtain $`2^p=2`$ or $`2^p=\frac12`$. This leads to the values $`p=1`$ and $`p=-1`$, i.e., $`v_1(s)=s`$ and $`v_2(s)=\frac1s`$ are solutions to (5.7.5).
2. The general solution to (5.7.5) is a linear combination of $`v_1(s)`$ and $`v_2(s)`$, i.e., $`v(s)=As+\frac Bs`$ (Eq. 5.7.6). For large values of $`s`$, the value of the perpetual American put must be given by (5.7.6). It remains to evaluate $`A`$ and $`B`$. Using the second boundary condition in (5.4.15), show that $`A`$ must be zero.
3. We have thus established that for large values of $`s`$, $`v(s)=\frac Bs`$ for some constant $`B`$ still to be determined. For small values of $`s`$, the value of the put is its intrinsic value $`4-s`$. We must choose $`B`$ so these two functions coincide at some point, i.e., we must find a value for $`B`$ so that, for some $`s\gt0`$, $`f_B(s)=\frac Bs-(4-s)`$ equals zero. Show that, when $`B\gt4`$, this function does not take the value 0 for any $`s\gt0`$, but, when $`B\le4`$, the equation $`f_B(s)=0`$ has a solution.
4. Let $`B`$ be less than or equal to 4, and let $`s_B`$ be a solution of the equation $`f_B(s)=0`$. Suppose $`s_B`$ is a stock price that can be attained in the model (i.e., $`s_B=2^j`$ for some integer $`j`$). Suppose further that the owner of the perpetual American put exercises the first time the stock price is $`s_B`$ or smaller. Then the discounted risk-neutral expected payoff of the put is $`v_B(S_0)`$, where $`v_B(s)`$ is given by $`v_B(s)=4-s`$ if $`s\le s_B`$ and $`v_B(s)=\frac Bs`$ if $`s\ge s_B`$ (Eq. 5.7.7). Which values of $`B`$ and $`s_B`$ give the owner the largest option value?
5. For $`s\lt s_B`$, the derivative of $`v_B(s)`$ is $`v_B'(s)=-1`$. For $`s\gt s_B`$, this derivative is $`v_B'(s)=-\frac{B}{s^2}`$. Show that the best value of $`B`$ for the option owner makes the derivative of $`v_B(s)`$ continuous at $`s=s_B`$ (i.e., the two formulas for $`v_B'(s)`$ give the same answer at $`s=s_B`$).

## 7. Cross-references

* **Theorem 5.2.3 (previous card, Section 5.2):** its moment-generating function $`\mathbb E\alpha^{\tau_m}`$ is used directly, at $`\alpha=4/5=1/(1+r)`$, to evaluate the expected discounted payoff of each policy $`\tau_{-m}`$ in (5.4.2)–(5.4.3).
* **Theorem 4.2.2 (Chapter 4, p. 95) and Theorems 4.4.2/4.4.4 (Chapter 4):** supply the discrete-time template for the three properties (i)–(iii) verified here, and the consumption/hedging construction of Eqs. (4.2.7)–(4.2.8) reused (with $`s`$ in place of $`S_n`$) in Exercise 5.7.
* **Theorem 4.3.2 (Optional sampling—Part I, Chapter 4, p. 99):** applied directly in the proof of property (iii) to obtain (5.4.9).
* **Chapter 8 of Volume II:** the continuous-time analysis for American derivative securities, for which this perpetual put serves as a bridge (p. 129).
