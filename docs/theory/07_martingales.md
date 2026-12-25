## 1. Concept and context

Under a risk-neutral probability measure, the discounted price of a non-dividend-paying stock has no systematic tendency to rise or fall, meaning its expected future value is equal to its current value. Martingales mathematically formalize this concept of a "fair game" in a multiperiod setting, allowing the linear pricing of derivatives by expressing intermediate values as conditional expectations of discounted terminal payoffs (Section 2.4, pp. 36–37). The book also notes that if a risk-neutral measure can be found in a model (a measure that agrees with the actual probability measure about which price paths have zero probability, and under which the discounted prices of all primary assets are martingales), then there is no arbitrage in the model; this is sometimes called the First Fundamental Theorem of Asset Pricing (Section 2.4, p. 41).

## 2. Formal definitions

Below are the mathematical objects introduced in this section, using the exact notation of the book:

* **Adapted Stochastic Process:** A sequence of random variables $`M_0, M_1, \dots, M_N`$, where each $`M_n`$ depends only on the first $`n`$ coin tosses, and $`M_0`$ is a constant (Definition 2.4.1, p. 36).
* **Martingale:** An adapted stochastic process satisfying (Definition 2.4.1(i), p. 36):

```math
M_n = \mathbb{E}_n[M_{n+1}], \quad n = 0, 1, \dots, N-1
```

* **Submartingale:** An adapted stochastic process satisfying (Definition 2.4.1(ii), p. 36):

```math
M_n \le \mathbb{E}_n[M_{n+1}], \quad n = 0, 1, \dots, N-1
```

* **Supermartingale:** An adapted stochastic process satisfying (Definition 2.4.1(iii), p. 37):

```math
M_n \ge \mathbb{E}_n[M_{n+1}], \quad n = 0, 1, \dots, N-1
```

* **Portfolio Process (Adapted):** A sequence $`\Delta_0, \Delta_1, \dots, \Delta_{N-1}`$ of random variables, where $`\Delta_n`$ represents the number of stock shares held from time $`n`$ to $`n+1`$ and depends only on the first $`n`$ coin tosses (p. 39).
* **Wealth Process:** The sequence of random variables $`X_0, X_1, \dots, X_N`$ generated recursively from initial capital $`X_0`$ by (p. 39):

```math
X_{n+1} = \Delta_n S_{n+1} + (1+r)(X_n - \Delta_n S_n), \quad n = 0, 1, \dots, N-1
```

* **Cash Flow Process:** A sequence of random variables $`C_0, C_1, \dots, C_N`$ such that each $`C_n`$ depends only on the first $`n`$ tosses $`\omega_1\dots\omega_n`$ (p. 42).
* **Value of Cash Flow Payments:** The price process $`V_n`$ representing the net present value at time $`n`$ of the future payments $`C_n, \dots, C_N`$ (pp. 42–43).

## 3. Key equations

```math
\frac{S_n}{(1+r)^n} = \tilde{\mathbb{E}}_n\left[ \frac{S_{n+1}}{(1+r)^{n+1}} \right] \quad \text{(2.4.1)}
```

```math
M_n = \mathbb{E}_n[M_{n+1}], \quad n = 0, 1, \dots, N-1 \quad \text{(2.4.2)}
```

```math
M_n = \mathbb{E}_n[M_m], \quad 0 \le n \le m \le N \quad \text{(2.4.3)}
```

```math
M_0 = \mathbb{E}M_n, \quad n = 0, 1, \dots, N \quad \text{(2.4.4)}
```

```math
\tilde{\mathbb{E}}_n\left[ \left(\frac{4}{5}\right)^{n+1} S_{n+1} \right] = \left(\frac{4}{5}\right)^nS_n \quad \text{(2.4.5)}
```

```math
X_{n+1} = \Delta_n S_{n+1} + (1+r)(X_n - \Delta_n S_n), \quad n = 0, 1, \dots, N-1 \quad \text{(2.4.6)}
```

```math
\frac{X_n}{(1+r)^n} = \tilde{\mathbb{E}}_n\left[ \frac{X_{n+1}}{(1+r)^{n+1}} \right], \quad n = 0, 1, \dots, N-1 \quad \text{(2.4.7)}
```

```math
\tilde{\mathbb{E}} \left[ \frac{X_n}{(1+r)^n} \right] = X_0, \quad n = 0, 1, \dots, N \quad \text{(2.4.8)}
```

```math
\frac{X_n}{(1+r)^n} = \tilde{\mathbb{E}}_n\left[ \frac{X_N}{(1+r)^N} \right] = \tilde{\mathbb{E}}_n\left[ \frac{V_N}{(1+r)^N} \right] \quad \text{(2.4.9)}
```

```math
\frac{V_n}{(1+r)^n} = \tilde{\mathbb{E}}_n\left[ \frac{V_N}{(1+r)^N} \right] \quad \text{(2.4.10)}
```

```math
V_n = \tilde{\mathbb{E}}_n\left[ \frac{V_N}{(1+r)^{N-n}} \right] \quad \text{(2.4.11)}
```

```math
\frac{V_n}{(1+r)^n} = \tilde{\mathbb{E}}_n\left[ \frac{V_{n+1}}{(1+r)^{n+1}} \right], \quad n = 0, 1, \dots, N-1 \quad \text{(2.4.12)}
```

```math
V_n = \tilde{\mathbb{E}}_n\left[ \sum_{k=n}^N \frac{C_k}{(1+r)^{k-n}} \right], \quad n = 0, 1, \dots, N \quad \text{(2.4.13)}
```

```math
C_n(\omega_1 \dots \omega_n) = V_n(\omega_1 \dots \omega_n) - \frac{1}{1+r}\left[\tilde{p}V_{n+1}(\omega_1 \dots \omega_n H) + \tilde{q}V_{n+1}(\omega_1 \dots \omega_n T)\right] \quad \text{(2.4.14)}
```

```math
\Delta_n(\omega_1 \dots \omega_n) = \frac{V_{n+1}(\omega_1 \dots \omega_n H) - V_{n+1}(\omega_1 \dots \omega_n T)}{S_{n+1}(\omega_1 \dots \omega_n H) - S_{n+1}(\omega_1 \dots \omega_n T)} \quad \text{(2.4.15)}
```

```math
X_{n+1} = \Delta_n S_{n+1} + (1+r)(X_n - C_n - \Delta_n S_n) \quad \text{(2.4.16)}
```

```math
X_n(\omega_1 \dots \omega_n) = V_n(\omega_1 \dots \omega_n) \quad \text{(2.4.17)}
```

```math
V_n = C_n + \tilde{\mathbb{E}}_n\left[ \sum_{k=n+1}^N \frac{C_k}{(1+r)^{k-n}} \right], \quad n = 0, 1, \dots, N-1 \quad \text{(2.4.18)}
```

```math
V_N = C_N \quad \text{(2.4.19)}
```

```math
X_{n+1}(\omega_1 \dots \omega_n H) = V_{n+1}(\omega_1 \dots \omega_n H) \quad \text{(2.4.20)}
```

```math
X_{n+1}(\omega_1 \dots \omega_n T) = V_{n+1}(\omega_1 \dots \omega_n T) \quad \text{(2.4.21)}
```

*Exercise 2.10 — wealth equation for a dividend-paying stock (p. 58):*

```math
X_{n+1} = \Delta_n S_{n+1} + (1+r)(X_n - \Delta_n S_n) + \Delta_n A_{n+1} Y_{n+1} S_n = \Delta_n Y_{n+1} S_n + (1+r)(X_n - \Delta_n S_n) \quad \text{(2.8.2)}
```

## 4. Assumptions and domain of validity

* **Zero-probability paths:** Definition 2.1.1 allows some outcomes to have zero probability (p. 26). The First Fundamental Theorem of Asset Pricing, as stated on p. 41, requires a risk-neutral measure that agrees with the actual probability measure about which price paths have zero probability.
* **No-Arbitrage Parameters:** Theorems 2.4.4, 2.4.7 and 2.4.8 are stated for the binomial model with $`0 \lt d \lt 1 + r \lt u`$ (pp. 38, 42), the no-arbitrage condition (1.1.2) of Chapter 1.
* **No Dividends:** The stock is assumed to pay no dividends (Theorem 2.4.4, p. 38). (The dividend-paying case is treated separately in Exercise 2.10).
* **Self-Financing Wealth:** Theorem 2.4.5 and Corollary 2.4.6 apply to wealth processes generated by (2.4.6) from an adapted portfolio process and a real initial wealth $`X_0`$ (pp. 40–41); the portfolio rebalancing at each step is financed by investing or borrowing, as necessary, from the money market (p. 39).

## 5. Theorems and proof outline

**Theorem 2.4.4 (Discounted Stock Price is a Martingale):** Consider the general binomial model with $`0 \lt d \lt 1+r \lt u`$, and let the risk-neutral probabilities be given by (2.3.1). Then, under the risk-neutral measure, the discounted stock price is a martingale, i.e., equation (2.4.1) holds at every time $`n`$ and for every sequence of coin tosses (p. 38).

*First Proof (Elementary Proof, which does not rely on Theorem 2.3.2, p. 39):*

1. **Conditional sum structure:** Fix $`n`$ and $`\omega_1 \dots \omega_n`$. Write the conditional expectation of $`\frac{S_{n+1}}{(1+r)^{n+1}}`$ based on information at time $`n`$ using the risk-neutral probabilities $`\tilde{p}`$ and $`\tilde{q}`$.
2. **Substitute next-step prices:** Replace the next-period stock values with their up and down realizations: $`S_{n+1}(\omega_1 \dots \omega_n H) = u S_n`$ and $`S_{n+1}(\omega_1 \dots \omega_n T) = d S_n`$.
3. **Factorization:** Factor out the common term $`S_n(\omega_1 \dots \omega_n)`$ and the discounting terms from the summation, leaving $`\tilde{p}u + \tilde{q}d`$.
4. **Incorporate risk-neutral definitions:** By (2.3.2), $`\tilde{p}u + \tilde{q}d = 1+r`$.
5. **Algebraic cancellation:** Cancel $`1+r`$ in the numerator with one factor of $`(1+r)^{n+1}`$ in the denominator to obtain $`\frac{S_n}{(1+r)^n}`$, completing the proof.

*Second Proof (Deeper Proof, using Theorem 2.3.2, p. 39):*

1. **Decompose the fraction:** Rewrite the target term inside the conditional expectation as $`\frac{S_{n+1}}{(1+r)^{n+1}} = \frac{S_n}{(1+r)^n} \cdot \frac{1}{1+r} \cdot \frac{S_{n+1}}{S_n}`$.
2. **Pull out known terms:** Since $`\frac{S_n}{(1+r)^n}`$ depends only on the first $`n`$ coin tosses, pull it outside the conditional expectation $`\tilde{\mathbb{E}}_n`$ using the "taking out what is known" property.
3. **Identify independent ratios:** This leaves the conditional expectation of $`\frac{1}{1+r} \frac{S_{n+1}}{S_n}`$. Note that the stock price ratio $`\frac{S_{n+1}}{S_n}`$ depends only on the $`(n+1)`$-st toss.
4. **Apply independence:** Apply the independence property (Theorem 2.3.2(iv)) to replace $`\tilde{\mathbb{E}}_n`$ with the unconditional expectation $`\tilde{\mathbb{E}}`$.
5. **Evaluate expectation:** Calculate $`\tilde{\mathbb{E}}\left[ \frac{S_{n+1}}{(1+r)S_n} \right] = \frac{1}{1+r} [\tilde{p}u + \tilde{q}d] = \frac{1+r}{1+r} = 1`$.
6. **Multiply out:** Multiply this result by the pulled-out factor $`\frac{S_n}{(1+r)^n}`$ to recover the martingale identity.

**Theorem 2.4.5 (Discounted Wealth is a Martingale):** Consider the binomial model with $`N`$ periods. Let $`\Delta_0, \Delta_1, \dots, \Delta_{N-1}`$ be an adapted portfolio process, let $`X_0`$ be a real number, and let the wealth process $`X_1, \dots, X_N`$ be generated recursively by (2.4.6). Then the discounted wealth process $`\frac{X_n}{(1+r)^n}`$, $`n = 0, 1, \dots, N`$, is a martingale under the risk-neutral measure, i.e., (2.4.7) holds (p. 40).

*Proof Outline:*

1. **Substitute wealth recursion:** Write the conditional expectation of the discounted wealth at $`n+1`$: $`\tilde{\mathbb{E}}_n \left[ \frac{X_{n+1}}{(1+r)^{n+1}}\right] = \tilde{\mathbb{E}}_n \left[ \frac{\Delta_n S_{n+1}}{(1+r)^{n+1}} + \frac{X_n - \Delta_n S_n}{(1+r)^{n}}\right]`$.
2. **Linearity expansion:** Use the linearity of conditional expectations (Theorem 2.3.2(i)) to split the expectation into stock-related and cash-related fractions.
3. **Factor out known variables:** Since $`\Delta_n`$, $`X_n`$, and $`S_n`$ are known at time $`n`$, apply "taking out what is known" (Theorem 2.3.2(ii)) to factor them outside of $`\tilde{\mathbb{E}}_n`$.
4. **Incorporate stock martingale property:** Use the martingale property of the discounted stock price (Theorem 2.4.4) to replace $`\tilde{\mathbb{E}}_n\left[ \frac{S_{n+1}}{(1+r)^{n+1}}\right]`$ with $`\frac{S_n}{(1+r)^n}`$.
5. **Simplify algebraically:** This reduces the right-hand side of the wealth equation to $`\Delta_n \frac{S_n}{(1+r)^n} + \frac{X_n - \Delta_n S_n}{(1+r)^n} = \frac{X_n}{(1+r)^n}`$. This proves the martingale relation (2.4.7).

**Corollary 2.4.6:** Under the conditions of Theorem 2.4.5, (2.4.8) holds. The corollary follows from the fact that the expected value of a martingale cannot change with time and so must always be equal to the time-zero value of the martingale (Remark 2.4.3); applying this fact to the $`\tilde{\mathbb{P}}`$-martingale $`\frac{X_n}{(1+r)^n}`$ gives (2.4.8) (p. 41).

**Theorem 2.4.7 (Risk-Neutral Pricing Formula):** Consider an $`N`$-period binomial asset-pricing model with $`0 \lt d \lt 1+r \lt u`$ and with risk-neutral probability measure $`\tilde{\mathbb{P}}`$. Let $`V_N`$ be a random variable (a derivative security paying off at time $`N`$) depending on the coin tosses. Then, for $`n`$ between $`0`$ and $`N`$, the price of the derivative security at time $`n`$ is given by the risk-neutral pricing formula (2.4.11). Furthermore, the discounted price of the derivative security is a martingale under $`\tilde{\mathbb{P}}`$; i.e., (2.4.12) holds. The random variables $`V_n`$ defined by (2.4.11) are the same as the random variable $`V_n`$ defined in Theorem 1.2.2 (p. 42).

*Proof Outline (derivation preceding the theorem, p. 41):*

1. **Replicating portfolio:** By Theorem 1.2.2 of Chapter 1, there is an initial wealth $`X_0`$ and a replicating portfolio process $`\Delta_0, \dots, \Delta_{N-1}`$ that generates a wealth process $`X_1, \dots, X_N`$ satisfying $`X_N = V_N`$, no matter how the coin tossing turns out.
2. **Multistep-ahead martingale property:** Because $`\frac{X_n}{(1+r)^n}`$ is a martingale (Theorem 2.4.5), the "multistep ahead" property of Remark 2.4.2 gives (2.4.9).
3. **Define the price:** According to Definition 1.2.3 of Chapter 1, the price of the derivative security at time $`n`$ is defined to be $`X_n`$ and denoted by $`V_n`$, so (2.4.9) may be rewritten as (2.4.10) or, equivalently, as (2.4.11).
4. **Remaining steps:** The book states that the remaining steps in the proof of Theorem 2.4.7 are outlined in Exercise 2.8 (p. 42).

**Theorem 2.4.8 (Cash Flow Valuation):** Consider an $`N`$-period binomial asset pricing model with $`0 \lt d \lt 1+r \lt u`$, and with risk-neutral probability measure $`\tilde{\mathbb{P}}`$. Let $`C_0, C_1, \dots, C_N`$ be a sequence of random variables such that each $`C_n`$ depends only on $`\omega_1 \dots \omega_n`$. The price at time $`n`$ of the derivative security that makes payments $`C_n, \dots, C_N`$ at times $`n, \dots, N`$, respectively, is (2.4.13). The price process $`V_n`$, $`n = 0, 1, \dots, N`$, satisfies (2.4.14). Define $`\Delta_n`$ by (2.4.15), where $`n`$ ranges between $`0`$ and $`N-1`$. If we set $`X_0 = V_0`$ and define recursively forward in time the portfolio values $`X_1, X_2, \dots, X_N`$ by (2.4.16), then (2.4.17) holds for all $`n`$ and all $`\omega_1 \dots \omega_n`$ (pp. 42–43).

Equations (2.4.18) and (2.4.19) are not part of the theorem: the book derives them right after it, by taking the payment $`C_n`$, which depends only on the first $`n`$ tosses, outside $`\tilde{\mathbb{E}}_n`$, and by setting $`n = N`$ in (2.4.13). An agent who is short the cash flows, starts with $`X_0 = V_0`$ and chooses the stock positions (2.4.15) has $`X_N = V_N = C_N`$ by (2.4.17) and (2.4.19), makes the final payment and is left with $`0`$; this is the justification for calling $`V_n`$ the value at time $`n`$ of the future cash flows, including the payment $`C_n`$ (p. 43).

*Proof Outline (pp. 43–44):*

1. **Induction:** To prove (2.4.17), proceed by induction on $`n`$. The induction hypothesis is $`X_n(\omega_1 \dots \omega_n) = V_n(\omega_1 \dots \omega_n)`$ for some $`n \in \{0, 1, \dots, N-1\}`$ and all $`\omega_1 \dots \omega_n`$; one needs to show (2.4.20) and (2.4.21).
2. **One-step relation:** From (2.4.18), iterated conditioning (Theorem 2.3.2(iii)) and (2.4.13) with $`n`$ replaced by $`n+1`$, $`V_n - C_n = \frac{1}{1+r}\left[\tilde{p}V_{n+1}(H) + \tilde{q}V_{n+1}(T)\right]`$ (the tosses $`\omega_1 \dots \omega_n`$ are suppressed).
3. **Compute $`X_{n+1}(H)`$:** Substitute (2.4.15) into (2.4.16), use $`S_{n+1}(H) = uS_n`$, $`S_{n+1}(T) = dS_n`$, the induction hypothesis and step 2, and use $`\frac{u-1-r}{u-d} = \tilde{q}`$ to obtain $`X_{n+1}(H) = (\tilde{p} + \tilde{q})V_{n+1}(H) = V_{n+1}(H)`$, which is (2.4.20). The proof of (2.4.21) is analogous.

## 6. Exercises in this section

* **Exercise 2.3 (p. 55):** Show that a convex function of a martingale is a submartingale. In other words, let $`M_0, M_1, \dots, M_N`$ be a martingale and let $`\varphi`$ be a convex function. Show that $`\varphi(M_0), \varphi(M_1), \dots, \varphi(M_N)`$ is a submartingale.

* **Exercise 2.4 (p. 55):** Toss a coin repeatedly. Assume the probability of head on each toss is $`\frac12`$, as is the probability of tail. Let $`X_j = 1`$ if the $`j`$th toss results in a head and $`X_j = -1`$ if the $`j`$th toss results in a tail. Consider the stochastic process $`M_0, M_1, M_2, \dots`$ defined by $`M_0 = 0`$ and $`M_n = \sum_{j=1}^n X_j`$, $`n \ge 1`$. This is called a symmetric random walk; with each head, it steps up one, and with each tail, it steps down one.
1. Using the properties of Theorem 2.3.2, show that $`M_0, M_1, M_2, \dots`$ is a martingale.
2. Let $`\sigma`$ be a positive constant and, for $`n \ge 0`$, define $`S_n = e^{\sigma M_n} \left( \frac{2}{e^\sigma + e^{-\sigma}} \right)^n`$. Show that $`S_0, S_1, S_2, \dots`$ is a martingale. Note that even though the symmetric random walk $`M_n`$ has no tendency to grow, the "geometric symmetric random walk" $`e^{\sigma M_n}`$ does have a tendency to grow. This is the result of putting a martingale into the (convex) exponential function (see Exercise 2.3). In order to again have a martingale, we must "discount" the geometric symmetric random walk, using the term $`\frac{2}{e^\sigma + e^{-\sigma}}`$ as the discount rate. This term is strictly less than one unless $`\sigma = 0`$.

* **Exercise 2.6 (Discrete-time stochastic integral) (p. 56):** Suppose $`M_0, M_1, \dots, M_N`$ is a martingale, and let $`\Delta_0, \Delta_1, \dots, \Delta_{N-1}`$ be an adapted process. Define the discrete-time stochastic integral (sometimes called a martingale transform) $`I_0, I_1, \dots, I_N`$ by setting $`I_0 = 0`$ and $`I_n = \sum_{j=0}^{n-1} \Delta_j (M_{j+1} - M_j)`$, $`n = 1, \dots, N`$. Show that $`I_0, I_1, \dots, I_N`$ is a martingale.

* **Exercise 2.8 (pp. 56–57):** Consider an $`N`$-period binomial model.
1. Let $`M_0, M_1, \dots, M_N`$ and $`M'_0, M'_1, \dots, M'_N`$ be martingales under the risk-neutral measure $`\tilde{\mathbb{P}}`$. Show that if $`M_N = M'_N`$ (for every possible outcome of the sequence of coin tosses), then, for each $`n`$ between $`0`$ and $`N`$, we have $`M_n = M'_n`$ (for every possible outcome of the sequence of coin tosses).
2. Let $`V_N`$ be the payoff at time $`N`$ of some derivative security. This is a random variable that can depend on all $`N`$ coin tosses. Define recursively $`V_{N-1}, V_{N-2}, \dots, V_0`$ by the algorithm (1.2.16) of Chapter 1. Show that $`V_0, \frac{V_1}{1+r}, \dots, \frac{V_{N-1}}{(1+r)^{N-1}}, \frac{V_N}{(1+r)^N}`$ is a martingale under $`\tilde{\mathbb{P}}`$.
3. Using the risk-neutral pricing formula (2.4.11) of this chapter, define $`V'_n = \tilde{\mathbb{E}}_n \left[ \frac{V_N}{(1+r)^{N-n}} \right]`$, $`n = 0, 1, \dots, N-1`$. Show that $`V'_0, \frac{V'_1}{1+r}, \dots, \frac{V'_{N-1}}{(1+r)^{N-1}}, \frac{V_N}{(1+r)^N}`$ is a martingale.
4. Conclude that $`V_n = V'_n`$ for every $`n`$ (i.e., the algorithm (1.2.16) of Theorem 1.2.2 of Chapter 1 gives the same derivative security prices as the risk-neutral pricing formula (2.4.11) of Chapter 2).

* **Exercise 2.10 (Dividend-paying stock) (p. 58):** We consider a binomial asset pricing model as in Chapter 1, except that, after each movement in the stock price, a dividend is paid and the stock price is reduced accordingly. To describe this in equations, we define $`Y_{n+1}(\omega_1 \dots \omega_n \omega_{n+1}) = u`$ if $`\omega_{n+1} = H`$ and $`Y_{n+1}(\omega_1 \dots \omega_n \omega_{n+1}) = d`$ if $`\omega_{n+1} = T`$. Note that $`Y_{n+1}`$ depends only on the $`(n+1)`$st coin toss. In the binomial model of Chapter 1, $`Y_{n+1}S_n`$ was the stock price at time $`n+1`$. In the dividend-paying model considered here, we have a random variable $`A_{n+1}(\omega_1 \dots \omega_n \omega_{n+1})`$, taking values in $`(0,1)`$, and the dividend paid at time $`n+1`$ is $`A_{n+1}Y_{n+1}S_n`$. After the dividend is paid, the stock price at time $`n+1`$ is $`S_{n+1} = (1 - A_{n+1})Y_{n+1}S_n`$. An agent who begins with initial capital $`X_0`$ and at each time $`n`$ takes a position of $`\Delta_n`$ shares of stock, where $`\Delta_n`$ depends only on the first $`n`$ coin tosses, has a portfolio value governed by the wealth equation (2.8.2) (see (2.4.6)).
1. Show that the discounted wealth process is a martingale under the risk-neutral measure (i.e., Theorem 2.4.5 still holds for the wealth process (2.8.2)). As usual, the risk-neutral measure is still defined by the equations $`\tilde{p} = \frac{1+r-d}{u-d}`$, $`\tilde{q} = \frac{u-1-r}{u-d}`$.
2. Show that the risk-neutral pricing formula still applies (i.e., Theorem 2.4.7 holds for the dividend-paying model).
3. Show that the discounted stock price is not a martingale under the risk-neutral measure (i.e., Theorem 2.4.4 no longer holds). However, if $`A_{n+1}`$ is a constant $`a \in (0,1)`$, regardless of the value of $`n`$ and the outcome of the coin tossing $`\omega_1 \dots \omega_{n+1}`$, then $`\frac{S_n}{(1-a)^n(1+r)^n}`$ is a martingale under the risk-neutral measure.

* **Exercise 2.11 (Put-call parity) (pp. 58–59):** Consider a stock that pays no dividend in an $`N`$-period binomial model. A European call has payoff $`C_N = (S_N - K)^+`$ at time $`N`$. The price $`C_n`$ of this call at earlier times is given by the risk-neutral pricing formula (2.4.11): $`C_n = \tilde{\mathbb{E}}_n\left[\frac{C_N}{(1+r)^{N-n}}\right]`$, $`n = 0, 1, \dots, N-1`$. Consider also a put with payoff $`P_N = (K - S_N)^+`$ at time $`N`$, whose price at earlier times is $`P_n = \tilde{\mathbb{E}}_n\left[\frac{P_N}{(1+r)^{N-n}}\right]`$, $`n = 0, 1, \dots, N-1`$. Finally, consider a forward contract to buy one share of stock at time $`N`$ for $`K`$ dollars. The price of this contract at time $`N`$ is $`F_N = S_N - K`$, and its price at earlier times is $`F_n = \tilde{\mathbb{E}}_n\left[\frac{F_N}{(1+r)^{N-n}}\right]`$, $`n = 0, 1, \dots, N-1`$. (Note that, unlike the call, the forward contract requires that the stock be purchased at time $`N`$ for $`K`$ dollars and has a negative payoff if $`S_N \lt K`$.)
1. If at time zero you buy a forward contract and a put, and hold them until expiration, explain why the payoff you receive is the same as the payoff of a call; i.e., explain why $`C_N = F_N + P_N`$.
2. Using the risk-neutral pricing formulas given above for $`C_n`$, $`P_n`$, and $`F_n`$ and the linearity of conditional expectations, show that $`C_n = F_n + P_n`$ for every $`n`$.
3. Using the fact that the discounted stock price is a martingale under the risk-neutral measure, show that $`F_0 = S_0 - \frac{K}{(1+r)^N}`$.
4. Suppose you begin at time zero with $`F_0`$, buy one share of stock, borrowing money as necessary to do that, and make no further trades. Show that at time $`N`$ you have a portfolio valued at $`F_N`$. (This is called a static replication of the forward contract. If you sell the forward contract for $`F_0`$ at time zero, you can use this static replication to hedge your short position in the forward contract.)
5. The forward price of the stock at time zero is defined to be that value of $`K`$ that causes the forward contract to have price zero at time zero. The forward price in this model is $`(1+r)^N S_0`$. Show that, at time zero, the price of a call struck at the forward price is the same as the price of a put struck at the forward price. This fact is called put-call parity.
6. If we choose $`K = (1+r)^N S_0`$, we just saw in (v) that $`C_0 = P_0`$. Do we have $`C_n = P_n`$ for every $`n`$?

* **Exercise 2.12 (Chooser option) (p. 59):** Let $`1 \le m \le N-1`$ and $`K \gt 0`$ be given. A chooser option is a contract sold at time zero that confers on its owner the right to receive either a call or a put at time $`m`$. The owner of the chooser may wait until time $`m`$ before choosing. The call or put chosen expires at time $`N`$ with strike price $`K`$. Show that the time-zero price of a chooser option is the sum of the time-zero price of a put, expiring at time $`N`$ and having strike price $`K`$, and a call, expiring at time $`m`$ and having strike price $`\frac{K}{(1+r)^{N-m}}`$. (Hint: Use put-call parity (Exercise 2.11).)

## 7. Cross-references

* **Chapter 1 Foundations:** Theorem 2.4.7 (Risk-Neutral Pricing) and Exercise 2.8 directly rely on the multiperiod replication results of Theorem 1.2.2 and the backward recursion formula (1.2.16).
* **Theorem 2.3.2 (Properties of Conditional Expectations):** linearity (i) is used in the proof of Theorem 2.4.5 and in Exercise 2.11(ii); taking out what is known (ii) is used in the second proof of Theorem 2.4.4 and in the proof of Theorem 2.4.5; independence (iv) is used in the second proof of Theorem 2.4.4 (the first proof does not rely on Theorem 2.3.2); iterated conditioning (iii) is used in Remarks 2.4.2 and 2.4.3 and in the proof of Theorem 2.4.8.
* **Section 3.2 Generalization:** The risk-neutral pricing framework is restated using state price densities and Radon-Nikodým derivative processes $`Z_n`$ in Theorem 3.2.7.
* **Chapter 4 Connections:** Discounted European option price martingales (Theorem 2.4.7) are contrasted against discounted American option prices, which are shown to be supermartingales under the risk-neutral measure.
* **Chapter 6 Term-Structure:** The book introduces Theorem 2.4.8 for securities that make a series of payments, such as coupon-paying bonds and interest rate swaps (p. 42). Chapter 6 prices coupon-paying bonds with a random interest rate, generalizing (2.4.13) (Section 6.2, pp. 153–154), and treats interest rate swaps among the fixed-income derivatives of Section 6.3.
* **Exercise 2.9 (Stochastic volatility, random interest rate):** this exercise of Section 2.8 (p. 57) extends the risk-neutral pricing formula to a random interest rate and is covered in `19_stochastic_volatility_random_interest_rate.md`.
