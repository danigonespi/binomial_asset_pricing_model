## 1. Concept and context

Section 1.2 extends the ideas of Section 1.1 to multiple periods: a coin is tossed repeatedly, and whenever it shows a head the stock price moves "up" by the factor $`u`$, whereas whenever it shows a tail the price moves "down" by the factor $`d`$; in addition there is a money market asset with a constant interest rate $`r`$, and the only assumption on these parameters is the no-arbitrage condition (1.1.2) (p. 8). A derivative security paying a random amount $`V_N`$ at time $`N`$, which may depend on all $`N`$ coin tosses, can be replicated by trading in the stock and the money market, and the initial capital required is its no-arbitrage price (Theorem 1.2.2, Section 1.2, pp. 8–15).

## 2. Formal definitions

* **$`S_0`$**: Initial stock price, which is positive (p. 8).
* **$`S_n(\omega_1 \dots \omega_n)`$**: Stock price at time $`n`$, which depends on the first $`n`$ coin tosses, e.g. $`S_2(HH) = u^2 S_0`$, $`S_2(HT) = S_2(TH) = udS_0`$, $`S_2(TT) = d^2 S_0`$ (pp. 8–9).
* **$`u`$**: Up factor.
* **$`d`$**: Down factor.
* **$`r`$**: Interest rate per period for investing and borrowing.
* **$`\omega_1 \omega_2 \dots \omega_n`$**: Sequence of the coin toss results (where $`\omega_i \in \{H, T\}`$).
* **$`\Delta_n(\omega_1 \dots \omega_n)`$**: Number of shares of stock held in the portfolio between times $`n`$ and $`n+1`$ (p. 12).
* **$`X_n(\omega_1 \dots \omega_n)`$**: Value of the portfolio at time $`n`$; when $`X_0`$ and the $`\Delta_n`$ are chosen to replicate a derivative security, the symbol $`V_n`$ is used in place of $`X_n`$ (p. 12).
* **$`V_N`$**: Random variable representing the payoff of the derivative security at time $`N`$.
* **$`V_n(\omega_1 \dots \omega_n)`$**: Price of the derivative security at time $`n`$ (Definition 1.2.3).
* **$`\tilde{p}, \tilde{q}`$**: Risk-neutral probabilities (1.2.15).

## 3. Key equations

```math
X_1 = \Delta_0 S_1 + (1+r)(V_0 - \Delta_0 S_0) \quad \text{(1.2.1)}
```

```math
X_1(H) = \Delta_0 S_1(H) + (1+r)(V_0 - \Delta_0 S_0) \quad \text{(1.2.2)}
```

```math
X_1(T) = \Delta_0 S_1(T) + (1+r)(V_0 - \Delta_0 S_0) \quad \text{(1.2.3)}
```

```math
V_2 = \Delta_1 S_2 + (1+r)(X_1 - \Delta_1 S_1) \quad \text{(1.2.4)}
```

```math
V_2(HH) = \Delta_1(H)S_2(HH) + (1+r)(X_1(H) - \Delta_1(H)S_1(H)) \quad \text{(1.2.5)}
```

```math
V_2(HT) = \Delta_1(H)S_2(HT) + (1+r)(X_1(H) - \Delta_1(H)S_1(H)) \quad \text{(1.2.6)}
```

```math
V_2(TH) = \Delta_1(T)S_2(TH) + (1+r)(X_1(T) - \Delta_1(T)S_1(T)) \quad \text{(1.2.7)}
```

```math
V_2(TT) = \Delta_1(T)S_2(TT) + (1+r)(X_1(T) - \Delta_1(T)S_1(T)) \quad \text{(1.2.8)}
```

```math
\Delta_1(T) = \frac{V_2(TH) - V_2(TT)}{S_2(TH) - S_2(TT)} \quad \text{(1.2.9)}
```

```math
X_1(T) = \frac{1}{1+r} [\tilde{p}V_2(TH) + \tilde{q}V_2(TT)] \quad \text{(1.2.10)}
```

```math
V_1(T) = \frac{1}{1+r} [\tilde{p}V_2(TH) + \tilde{q}V_2(TT)] \quad \text{(1.2.11)}
```

```math
\Delta_1(H) = \frac{V_2(HH) - V_2(HT)}{S_2(HH) - S_2(HT)} \quad \text{(1.2.12)}
```

```math
V_1(H) = \frac{1}{1+r} [\tilde{p}V_2(HH) + \tilde{q}V_2(HT)] \quad \text{(1.2.13)}
```

```math
X_{n+1} = \Delta_n S_{n+1} + (1+r)(X_n - \Delta_n S_n) \quad \text{(1.2.14)}
```

```math
\tilde{p} = \frac{1+r-d}{u-d}, \quad \tilde{q} = \frac{u-1-r}{u-d} \quad \text{(1.2.15)}
```

```math
V_n(\omega_1\omega_2\dots\omega_n) = \frac{1}{1+r}[\tilde{p}V_{n+1}(\omega_1\omega_2\dots\omega_nH) + \tilde{q}V_{n+1}(\omega_1\omega_2\dots\omega_nT)] \quad \text{(1.2.16)}
```

```math
\Delta_n(\omega_1\dots\omega_n) = \frac{V_{n+1}(\omega_1\dots\omega_nH) - V_{n+1}(\omega_1\dots\omega_nT)}{S_{n+1}(\omega_1\dots\omega_nH) - S_{n+1}(\omega_1\dots\omega_nT)} \quad \text{(1.2.17)}
```

```math
X_N(\omega_1\omega_2\dots\omega_N) = V_N(\omega_1\omega_2\dots\omega_N) \text{ for all } \omega_1\omega_2\dots\omega_N \quad \text{(1.2.18)}
```

*(The book prints the right-hand side of (1.2.18) as* $`V_N(\omega_1\omega_2\dots\omega_n)`$*, with a lowercase* $`n`$ *(p. 12); since* $`V_N`$ *depends on all* $`N`$ *tosses, the intended argument is* $`\omega_1\omega_2\dots\omega_N`$*. This correction is our reading, not one stated in the book.)*

```math
X_n(\omega_1\dots\omega_n) = V_n(\omega_1\dots\omega_n) \text{ for all } \omega_1\omega_2\dots\omega_n \quad \text{(1.2.19)}
```

```math
X_{n+1}(H) = \Delta_n u S_n + (1+r)(X_n - \Delta_n S_n) \quad \text{(1.2.20)}
```

## 4. Assumptions and domain of validity

* **No-arbitrage condition:** The only assumption on the parameters $`u`$, $`d`$ and $`r`$ is the no-arbitrage condition $`0 \lt d \lt 1+r \lt u`$ of (1.1.2) (p. 8), which Theorem 1.2.2 assumes.
* **Inherited assumptions:** The assumptions listed in Section 1.1 (divisible shares, equal rates for borrowing and investing, zero bid-ask spread, two possible values in each period) remain in force.
* **Payoffs at a specified time:** At this point only payoffs that come at a specified time are considered; there is no possibility of early exercise (p. 12).

## 5. Theorems and proof outline

**Theorem 1.2.2 (Replication in the multiperiod binomial model):** Consider an $`N`$-period binomial asset-pricing model, with $`0 \lt d \lt 1+r \lt u`$, and with $`\tilde{p}`$, $`\tilde{q}`$ given by (1.2.15). Let $`V_N`$ be a random variable (a derivative security paying off at time $`N`$) depending on the first $`N`$ coin tosses. Define recursively backward in time the random variables $`V_{N-1}, V_{N-2}, \dots, V_0`$ by (1.2.16), so that each $`V_n`$ depends on the first $`n`$ coin tosses, and define $`\Delta_n`$ by (1.2.17). If we set $`X_0 = V_0`$ and define recursively forward in time the portfolio values $`X_1, X_2, \dots, X_N`$ by (1.2.14), then we will have (1.2.18) (p. 12).

*Proof outline (p. 13):*

1. The proof is by forward induction on $`n`$ that (1.2.19) holds for $`n`$ between $`0`$ and $`N`$; the case $`n = 0`$ is given by the definition of $`X_0`$ as $`V_0`$, and the case $`n = N`$ is what we want to show.
2. For the induction step, (1.2.19) is assumed for fixed $`\omega_1\dots\omega_n`$, and (1.2.14) gives $`X_{n+1}(H) = \Delta_n u S_n + (1+r)(X_n - \Delta_n S_n)`$, which is (1.2.20).
3. From (1.2.17), $`\Delta_n = \frac{V_{n+1}(H) - V_{n+1}(T)}{(u-d)S_n}`$. Substituting this into (1.2.20) and using the induction hypothesis and the definition (1.2.16) of $`V_n`$ gives $`X_{n+1}(H) = (1+r)X_n + \Delta_n S_n(u - (1+r)) = \dots = V_{n+1}(H)`$.
4. A similar argument (Exercise 1.4) shows $`X_{n+1}(\omega_1 \dots \omega_n T) = V_{n+1}(\omega_1 \dots \omega_n T)`$, which completes the induction.

**Definition 1.2.3:** For $`n = 1, 2, \dots, N`$, the random variable $`V_n(\omega_1 \dots \omega_n)`$ in Theorem 1.2.2 is defined to be the price of the derivative security at time $`n`$ if the outcomes of the first $`n`$ tosses are $`\omega_1 \dots \omega_n`$. The price of the derivative security at time zero is defined to be $`V_0`$ (p. 12).

## 6. Exercises in this section

* **Example 1.2.1 (p. 9):** The particular three-period model with $`S_0 = 4`$, $`u = 2`$ and $`d = \frac{1}{2}`$ has the stock prices of Figure 1.2.2: $`S_1(H) = 8`$, $`S_1(T) = 2`$; $`S_2(HH) = 16`$, $`S_2(HT) = S_2(TH) = 4`$, $`S_2(TT) = 1`$; $`S_3(HHH) = 32`$, $`S_3(HHT) = S_3(HTH) = S_3(THH) = 8`$, $`S_3(HTT) = S_3(THT) = S_3(TTH) = 2`$, $`S_3(TTT) = 0.50`$.
* **Example 1.2.4 (Lookback option) (pp. 14–15):** In the three-period model with $`S_0=4`$, $`u=2`$, $`d=1/2`$ and $`r=1/4`$, so that $`\tilde{p} = \tilde{q} = 1/2`$, the lookback option pays $`V_3 = \max_{0\le n \le 3} S_n - S_3`$.\
Final payoff values evaluated:\
$`V_3(HHH) = 32 - 32 = 0`$, $`V_3(HHT) = 16 - 8 = 8`$\
$`V_3(HTH) = 8 - 8 = 0`$, $`V_3(HTT) = 8 - 2 = 6`$\
$`V_3(THH) = 8 - 8 = 0`$, $`V_3(THT) = 4 - 2 = 2`$\
$`V_3(TTH) = 4 - 2 = 2`$, $`V_3(TTT) = 4 - 0.50 = 3.50`$\
Values at step 2:\
$`V_2(HH) = \frac{4}{5}[\frac{1}{2}(0) + \frac{1}{2}(8)] = 3.20`$\
$`V_2(HT) = \frac{4}{5}[\frac{1}{2}(0) + \frac{1}{2}(6)] = 2.40`$\
$`V_2(TH) = \frac{4}{5}[\frac{1}{2}(0) + \frac{1}{2}(2)] = 0.80`$\
$`V_2(TT) = \frac{4}{5}[\frac{1}{2}(2) + \frac{1}{2}(3.50)] = 2.20`$\
Values at step 1:\
$`V_1(H) = \frac{4}{5}[\frac{1}{2}(3.20) + \frac{1}{2}(2.40)] = 2.24`$\
$`V_1(T) = \frac{4}{5}[\frac{1}{2}(0.80) + \frac{1}{2}(2.20)] = 1.20`$\
Value at step 0:\
$`V_0 = \frac{4}{5}[\frac{1}{2}(2.24) + \frac{1}{2}(1.20)] = 1.376`$.\
An agent who sells the lookback option at time zero for $`1.376`$ can hedge her short position by buying $`\Delta_0 = \frac{V_1(H) - V_1(T)}{S_1(H) - S_1(T)} = \frac{2.24 - 1.20}{8 - 2} = 0.1733`$ shares of stock. This costs $`0.6933`$, which leaves $`1.376 - 0.6933 = 0.6827`$ to invest in the money market at $`25\%`$; at time one she has $`0.8533`$ in the money market, and her stock is worth $`1.3867`$ if the stock goes up to $`8`$ (total $`2.24 = V_1(H)`$) and $`0.3467`$ if it goes down to $`2`$ (total $`1.20 = V_1(T)`$) (p. 15).
* **Exercise 1.4 (p. 21):** In the proof of Theorem 1.2.2, show under the induction hypothesis that $`X_{n+1}(\omega_1\omega_2 \dots \omega_n T) = V_{n+1}(\omega_1\omega_2 \dots \omega_n T)`$.
* **Exercise 1.5 (p. 21):** In Example 1.2.4, we considered an agent who sold the lookback option for $`V_0 = 1.376`$ and bought $`\Delta_0 = 0.1733`$ shares of stock at time zero. At time one, if the stock goes up, she has a portfolio valued at $`V_1(H) = 2.24`$. Assume that she now takes a position of $`\Delta_1(H) = \frac{V_2(HH) - V_2(HT)}{S_2(HH) - S_2(HT)}`$ in the stock. Show that, at time two, if the stock goes up again, she will have a portfolio valued at $`V_2(HH) = 3.20`$, whereas if the stock goes down, her portfolio will be worth $`V_2(HT) = 2.40`$. Finally, under the assumption that the stock goes up in the first period and down in the second period, assume the agent takes a position of $`\Delta_2(HT) = \frac{V_3(HTH) - V_3(HTT)}{S_3(HTH) - S_3(HTT)}`$ in the stock. Show that, at time three, if the stock goes up in the third period, she will have a portfolio valued at $`V_3(HTH) = 0`$, whereas if the stock goes down, her portfolio will be worth $`V_3(HTT) = 6`$. In other words, she has hedged her short position in the option.
* **Exercise 1.7 (Hedging a long position—multiple periods) (p. 22):** Consider a bank that has a long position in the lookback option of Example 1.2.4. The bank intends to hold this option until expiration and receive the payoff $`V_3`$. At time zero, the bank has capital $`V_0 = 1.376`$ tied up in the option and wants to earn the interest rate of $`25\%`$ on this capital until time three (i.e., without investing any more money, and regardless of how the coin tossing turns out, the bank wants to have $`\left(\frac{5}{4}\right)^3 \cdot 1.376 = 2.6875`$ at time three, after collecting the payoff from the lookback option at time three). Specify how the bank's trader should invest in the stock and the money market account to accomplish this.

## 7. Cross-references

* **Section 1.1 (01_one_period_model.md):** The one-period replication argument and Exercise 1.6, the one-period version of Exercise 1.7.
* **Section 1.3 (03_computational_reduction.md):** Organizes the algorithm of Theorem 1.2.2 efficiently, by expressing $`V_n`$ as a function of the stock price (Example 1.3.1) or of the stock price and its running maximum (Example 1.3.2, the lookback option of Example 1.2.4).
* **Chapter 2:** The replication algorithm is recast in the language of conditional expectations and martingales: the risk-neutral pricing formula of Theorem 2.4.7 gives the same prices as Theorem 1.2.2 (Exercise 2.8, 07_martingales.md).
