## 1. Concept and context

The Markov property in discrete-time finance asserts that the conditional expectation of any future function of a stochastic process depends only on its current state, rendering its historical path irrelevant for forecasting. In Section 1.3 the computational requirements of the pricing algorithm of Theorem 1.2.2 were reduced by thinking carefully about what information needs to be remembered from period to period; Section 2.5 (pp. 44–52) formalizes the procedure for determining what is relevant and what is not (p. 44). This allows derivative pricing to move from path-dependent random variables to nonrandom functions of state variables: if the payoff of a derivative security is random only through its dependence on $`X_N`$, there is a version of the pricing algorithm in which path information need not be stored (p. 45).

## 2. Formal definitions

Below are the mathematical objects introduced in this section, using the exact notation of the book:

* **One-Dimensional Markov Process (Definition 2.5.1, p. 45):** Let $`X_0, X_1, \dots, X_N`$ be an adapted process on a binomial asset-pricing model. If, for every $`n`$ between $`0`$ and $`N-1`$ and for every function $`f(x)`$, there is another function $`g(x)`$ (depending on $`n`$ and $`f`$) such that:

```math
\mathbb{E}_n[f(X_{n+1})] = g(X_n)
```

we say that $`X_0, X_1, \dots, X_N`$ is a Markov process.

* **Running Maximum Process (Example 2.5.4, p. 48):** The adapted process $`M_0, M_1, \dots, M_N`$ representing the maximum stock price achieved up to date $`n`$, defined as:

```math
M_n = \max_{0 \le k \le n} S_k
```

* **$`K`$-Dimensional Markov Process (Definition 2.5.5, p. 49):** Let $`\{(X_n^1, \dots, X_n^K); n = 0, 1, \dots, N\}`$ be a $`K`$-dimensional adapted process (i.e., $`K`$ one-dimensional adapted processes). If, for every $`n`$ between $`0`$ and $`N-1`$ and for every function $`f(x^1, \dots, x^K)`$, there is another function $`g(x^1, \dots, x^K)`$ (depending on $`n`$ and $`f`$) such that:

```math
\mathbb{E}_n[f(X_{n+1}^1, \dots, X_{n+1}^K)] = g(X_n^1, \dots, X_n^K)
```

we say that $`\{(X_n^1, \dots, X_n^K); n = 0, 1, \dots, N\}`$ is a $`K`$-dimensional Markov process.

* **State-Variable Pricing Functions (Theorem 2.5.8, p. 52):** Nonrandom functions $`v_n(x)`$ such that $`V_n = v_n(X_n)`$, where $`X_n`$ is the underlying Markov process and $`V_n`$ is the option price at time $`n`$.

## 3. Key equations

```math
\mathbb{E}_n[f(X_{n+1})] = g(X_n) \quad \text{(2.5.1)}
```

```math
v_n(s) = \frac{1}{1+r} \left[\tilde{p}v_{n+1}(us)+\tilde{q}v_{n+1}(ds)\right], \quad n = N-1, N-2 , \dots,0 \quad \text{(2.5.2)}
```

```math
g(x^1, \dots, x^K) = \mathbb{E} f(x^1, \dots, x^K, Y^1, \dots, Y^L) \quad \text{(2.5.3)}
```

```math
\mathbb{E}_n [ f(X^1, \dots, X^K, Y^1, \dots, Y^L) ] = g(X^1, \dots, X^K) \quad \text{(2.5.4)}
```

```math
g(x) = \mathbb{E} f(x, Y) \quad \text{(2.5.3)'}
```

```math
\mathbb{E}_n[f(X, Y)] = g(X) \quad \text{(2.5.4)'}
```

```math
\mathbb{E}_n[f(X_{n+1}^1, \dots, X_{n+1}^K)] = g(X_n^1, \dots, X_n^K) \quad \text{(2.5.5)}
```

```math
\mathbb{E}_n[h(X_m)] = g(X_n) \quad \text{(2.5.6)}
```

```math
\mathbb{E}_n[h(X_m^1, \dots, X_m^K)] = g(X_n^1, \dots, X_n^K) \quad \text{(2.5.7)}
```

```math
v_n(s, m) = \frac{1}{1+r} \tilde{\mathbb{E}}_n \left[ v_{n+1}\left(s \cdot \frac{S_{n+1}}{S_n}, m \vee \left(s \cdot \frac{S_{n+1}}{S_n}\right)\right) \right] = \frac{1}{1+r} \left[ \tilde{p} v_{n+1}(u s, m \vee (u s)) + \tilde{q} v_{n+1}(d s, m \vee (d s)) \right] \quad \text{(2.5.8)}
```

```math
v_n(s, m) = \frac{1}{1+r} [ \tilde{p} v_{n+1}(u s, m \vee (u s)) + \tilde{q} v_{n+1}(d s, m) ], \quad m \ge s > 0,\ n = N-1, N-2, \dots, 0 \quad \text{(2.5.9)}
```

```math
V_n = v_n(X_n), \quad n = 0, 1, \dots, N \quad \text{(2.5.10)}
```

## 4. Assumptions and domain of validity

* **Measure under which the process is Markov:** The stock price process is Markov under either the actual or the risk-neutral probability measure (Example 2.5.2, p. 45), and the same holds for the two-dimensional process $`\{(S_n, M_n)\}`$ (Example 2.5.6, p. 49). Theorem 2.5.8 requires the Markov property under the risk-neutral measure $`\tilde{\mathbb{P}}`$ (p. 52).
* **Domain of the running-maximum recursion:** The value of $`v_n(s, m)`$ is only needed when $`m \ge s`$, since $`M_n \ge S_n`$. When $`m \ge s`$ and $`d \le 1`$, as it usually is, $`m \vee (ds) = m`$, which turns (2.5.8) into (2.5.9) (p. 52).
* **The running maximum is not Markov (Example 2.5.4, p. 48):** Consider the three-period model of Figure 2.3.1 ($`S_0 = 4`$, $`u = 2`$, $`d = 0.5`$) with probabilities $`p = \frac23`$ and $`q = \frac13`$, and compare the paths $`TH`$ and $`TT`$ at time $`n = 2`$ (Figure 2.5.1).
  * Path $`TH`$: $`S_0 = 4`$, $`S_1(T) = 2`$, $`S_2(TH) = 4`$, so $`M_2(TH) = \max(4, 2, 4) = 4`$. The next stock price is $`S_3(THH) = 8`$ or $`S_3(THT) = 2`$, so $`M_3(THH) = 8`$ and $`M_3(THT) = 4`$, and $`\mathbb{E}_2[M_3](TH) = \frac23 M_3(THH) + \frac13 M_3(THT) = \frac{16}{3} + \frac43 = 6\frac23`$.
  * Path $`TT`$: $`S_0 = 4`$, $`S_1(T) = 2`$, $`S_2(TT) = 1`$, so $`M_2(TT) = \max(4, 2, 1) = 4`$. The next stock price is $`S_3(TTH) = 2`$ or $`S_3(TTT) = 0.50`$, so $`M_3(TTH) = M_3(TTT) = 4`$, and $`\mathbb{E}_2[M_3](TT) = \frac23 M_3(TTH) + \frac13 M_3(TTT) = \frac83 + \frac43 = 4`$.
  * Since $`M_2(TH) = M_2(TT) = 4`$, there cannot be a function $`g`$ such that $`\mathbb{E}_2[M_3](TH) = g(M_2(TH))`$ and $`\mathbb{E}_2[M_3](TT) = g(M_2(TT))`$: the right-hand sides would be the same, but the left-hand sides would not. The maximum-to-date process is not Markov because recording only that the value of the maximum-to-date at time two is $`4`$, without recording the value of the stock price at time two, neglects information relevant to the evolution of the maximum-to-date process after time two. (The book prints $`\mathbb{E}_3[M_3](TH) = g(M_2(TH))`$ and $`\mathbb{E}_3[M_3](TT) = g(M_2(TT))`$ in this sentence; since the argument conditions on the information at time two, as in the two computations just above, the conditional expectations must be $`\mathbb{E}_2`$. This correction is our reading, not one stated in the book.)

## 5. Theorems and proof outline

**Lemma 2.5.3 (Independence):** In the $`N`$-period binomial asset pricing model, let $`n`$ be an integer between $`0`$ and $`N`$. Suppose the random variables $`X^1, \dots, X^K`$ depend only on coin tosses $`1`$ through $`n`$ and the random variables $`Y^1, \dots, Y^L`$ depend only on coin tosses $`n+1`$ through $`N`$. (The superscripts $`1, \dots, K`$ on $`X`$ and $`1, \dots, L`$ on $`Y`$ are superscripts, not exponents.) Let $`f(x^1, \dots, x^K, y^1, \dots, y^L)`$ be a function of dummy variables $`x^1, \dots, x^K`$ and $`y^1, \dots, y^L`$, and define:

```math
g(x^1, \dots, x^K) = \mathbb{E} f(x^1, \dots, x^K, Y^1, \dots, Y^L) \quad \text{(2.5.3)}
```

Then

```math
\mathbb{E}_n [ f(X^1, \dots, X^K, Y^1, \dots, Y^L) ] = g(X^1, \dots, X^K) \quad \text{(2.5.4)}
```

*Proof Outline (for the case* $`K=L=1`$*, in which (2.5.3) and (2.5.4) take the forms (2.5.3)' and (2.5.4)', p. 47):*

1. **Fix historical path:** Let $`\omega_1\dots\omega_n`$ be a fixed, arbitrary sequence of the first $`n`$ tosses.
2. **Apply Conditional Expectation definition:** Write $`\mathbb{E}_n[f(X, Y)](\omega_1\dots\omega_n)`$ as a sum over the future coin tosses $`\omega_{n+1}\dots\omega_N`$ using (2.3.6):

```math
\mathbb{E}_n[f(X,Y)](\omega_1\dots\omega_n) = \sum_{\omega_{n+1}\dots\omega_N} f(X(\omega_1\dots\omega_n), Y(\omega_{n+1}\dots\omega_N)) p^{\#H(\omega_{n+1}\dots\omega_N)} q^{\#T(\omega_{n+1}\dots\omega_N)}
```

3. **Treat known variables as constants:** On the right-hand side of the sum, replace the random variable $`X(\omega_1\dots\omega_n)`$ with the constant value $`x`$ because it is fully determined by the first $`n`$ tosses.
4. **Rewrite as unconditional expectation:** Observe that the resulting sum matches exactly the definition of the unconditional expectation $`\mathbb{E}[f(x, Y)]`$:

```math
g(x) = \mathbb{E}[f(x, Y)] = \sum_{\omega_{n+1}\dots\omega_N} f(x, Y(\omega_{n+1}\dots\omega_N)) p^{\#H(\omega_{n+1}\dots\omega_N)} q^{\#T(\omega_{n+1}\dots\omega_N)}
```

5. **Reintroduce the random variable:** Substitute the dummy variable $`x`$ back with $`X(\omega_1\dots\omega_n)`$ to conclude that $`\mathbb{E}_n[f(X, Y)](\omega_1\dots\omega_n) = g(X(\omega_1\dots\omega_n))`$ $`\blacksquare`$. (The book prints this last equality with $`\omega_1\dots\omega_N`$ on both sides; since both sides are functions of the first $`n`$ tosses only, the arguments must be $`\omega_1\dots\omega_n`$. This correction is our reading, not one stated in the book.)

**Remark 2.5.7 (Multi-step-ahead Markov property, pp. 49–50):** The one-step-ahead Markov property of Definitions 2.5.1 and 2.5.5 implies, by iterated conditioning (Theorem 2.3.2(iii)), that whenever $`0 \le n \le m \le N`$ and $`h`$ is any function, there is another function $`g`$ such that (2.5.6) holds, and similarly (2.5.7) in the $`K`$-dimensional case. (The book cites "the iterated conditioning property (iii) of Theorem 2.3.3" here; iterated conditioning is property (iii) of Theorem 2.3.2. This correction is our reading, not one stated in the book.)

**Theorem 2.5.8 (Pricing on Markov Processes):** Let $`X_0, X_1, \dots, X_N`$ be a Markov process under the risk-neutral probability measure $`\tilde{\mathbb{P}}`$ in the binomial model. Let $`v_N(x)`$ be a function of the dummy variable $`x`$, and consider a derivative security whose payoff at time $`N`$ is $`v_N(X_N)`$. Then, for each $`n`$ between $`0`$ and $`N`$, the price $`V_n`$ of this derivative security is some function $`v_n`$ of $`X_n`$, i.e., (2.5.10) holds. There is a recursive algorithm for computing $`v_n`$ whose exact formula depends on the underlying Markov process $`X_0, X_1, \dots, X_N`$. Analogous results hold if the underlying Markov process is multidimensional (p. 52).

*Proof Outline:* The book gives no separate proof; the theorem summarizes the discussion of pp. 50–52.

1. **Existence of $`v_n`$:** The risk-neutral pricing formula (2.4.11) gives $`V_n(\omega_1\dots\omega_n) = \tilde{\mathbb{E}}_n\left[\frac{V_N}{(1+r)^{N-n}}\right](\omega_1\dots\omega_n)`$ with $`V_N = v_N(X_N)`$. The multi-step-ahead Markov property (2.5.6) implies that there is a function $`v_n`$ such that this conditional expectation equals $`v_n(X_n(\omega_1\dots\omega_n))`$, so $`V_n = v_n(X_n)`$ (pp. 50–51).
2. **Recursive algorithm:** Instead of computing the random variables $`V_n`$, one can compute the functions $`v_n`$, which is generally much more manageable computationally (p. 51). The recursion comes from $`V_n = \frac{1}{1+r}\tilde{\mathbb{E}}_n[V_{n+1}]`$, the one-step form of (2.4.12): when the Markov process is the stock price itself, this gives the algorithm (2.5.2) (Example 2.5.2, pp. 45–46); for the two-dimensional process $`(S_n, M_n)`$, the Independence Lemma 2.5.3 gives (2.5.8) and (2.5.9) (pp. 51–52).

## 6. Exercises in this section

* **Exercise 2.5 (pp. 55–56):** Let $`M_0, M_1, M_2, \dots`$ be the symmetric random walk of Exercise 2.4, and define $`I_0 = 0`$ and $`I_n = \sum_{j=0}^{n-1} M_j (M_{j+1} - M_j)`$, $`n = 1, 2, \dots`$.
1. Show that $`I_n = \frac12 M_n^2 - \frac{n}{2}`$.
2. Let $`n`$ be an arbitrary nonnegative integer, and let $`f(i)`$ be an arbitrary function of a variable $`i`$. In terms of $`n`$ and $`f`$, define another function $`g(i)`$ satisfying $`\mathbb{E}_n[f(I_{n+1})] = g(I_n)`$. Note that although the function $`g(I_n)`$ on the right-hand side of this equation may depend on $`n`$, the only random variable that may appear in its argument is $`I_n`$; the random variable $`M_n`$ may not appear. You will need to use the formula in part (i). The conclusion of part (ii) is that the process $`I_0, I_1, I_2, \dots`$ is a Markov process.

* **Exercise 2.7 (p. 56):** In a binomial model, give an example of a stochastic process that is a martingale but is not Markov.

* **Exercise 2.13 (Asian option) (pp. 59–60):** Consider an $`N`$-period binomial model. An Asian option has a payoff based on the average stock price, i.e., $`V_N = f\left(\frac{1}{N+1} \sum_{n=0}^N S_n\right)`$, where the function $`f`$ is determined by the contractual details of the option.
1. Define $`Y_n = \sum_{k=0}^n S_k`$ and use the Independence Lemma 2.5.3 to show that the two-dimensional process $`(S_n, Y_n)`$, $`n = 0, 1, \dots, N`$ is Markov.
2. According to Theorem 2.5.8, the price $`V_n`$ of the Asian option at time $`n`$ is some function $`v_n`$ of $`S_n`$ and $`Y_n`$; i.e., $`V_n = v_n(S_n, Y_n)`$, $`n = 0, 1, \dots, N`$. Give a formula for $`v_N(s, y)`$, and provide an algorithm for computing $`v_n(s, y)`$ in terms of $`v_{n+1}`$.

* **Exercise 2.14 (Asian option continued) (p. 60):** Consider an $`N`$-period binomial model, and let $`M`$ be a fixed number between $`0`$ and $`N-1`$. Consider an Asian option whose payoff at time $`N`$ is $`V_N = f\left(\frac{1}{N-M} \sum_{n=M+1}^N S_n\right)`$, where again the function $`f`$ is determined by the contractual details of the option.
1. Define $`Y_n = 0`$ if $`0 \le n \le M`$, and $`Y_n = \sum_{k=M+1}^n S_k`$ if $`M+1 \le n \le N`$. Show that the two-dimensional process $`(S_n, Y_n)`$, $`n = 0, 1, \dots, N`$ is Markov (under the risk-neutral measure $`\tilde{\mathbb{P}}`$).
2. According to Theorem 2.5.8, the price $`V_n`$ of the Asian option at time $`n`$ is some function $`v_n`$ of $`S_n`$ and $`Y_n`$, i.e., $`V_n = v_n(S_n, Y_n)`$, $`n = 0, 1, \dots, N`$. Of course, when $`n \le M`$, $`Y_n`$ is not random and does not need to be included in this function. Thus, for such $`n`$ we should seek a function $`v_n`$ of $`S_n`$ alone and have $`V_n = v_n(S_n)`$ if $`0 \le n \le M`$, and $`V_n = v_n(S_n, Y_n)`$ if $`M+1 \le n \le N`$. Give a formula for $`v_N(s, y)`$, and provide an algorithm for computing $`v_n`$ in terms of $`v_{n+1}`$. Note that the algorithm is different for $`n \lt M`$ and $`n \gt M`$, and there is a separate transition formula for $`v_M(s)`$ in terms of $`v_{M+1}(\cdot, \cdot)`$.

## 7. Cross-references

* **Chapter 1 Precursor (Section 1.3, p. 15):** The computational lookback option pricing algorithm in Example 1.3.2 is cited as the primary precursor and concrete application of this formalization. It priced a payoff of $`V_3 = M_3 - S_3`$ using functions of $`(S_n, M_n)`$ without storing the history of coin tosses; the book notes that this used the two-dimensional Markov process $`\{(S_n, M_n)\}`$ implicitly (p. 51), and Example 2.5.6 shows that this process is Markov.
* **Section 2.3 (Conditional Expectations):** The book presents the Independence Lemma (Lemma 2.5.3) as a generalization of the "taking out what is known" property of Theorem 2.3.2(ii) (p. 33), and its explanation uses the independence property of Theorem 2.3.2(iv) (p. 33) to replace the conditional expectation by the unconditional expectation in (2.5.3)' (p. 47).
* **Risk-Neutral Pricing Connection:** The pricing algorithm (2.5.2) and (2.5.9) simplifies the general multiperiod pricing formula of Theorem 2.4.7 (p. 42) into a backward recursive equation on nonrandom state functions.
* **Continuous-Time Development:** The book notes that in continuous time the analogues of the recursive equations (2.5.9) are partial differential equations, and that the process that gets from the continuous-time analogue of the risk-neutral pricing formula to these partial differential equations is the Feynman-Kac Theorem (p. 52).
