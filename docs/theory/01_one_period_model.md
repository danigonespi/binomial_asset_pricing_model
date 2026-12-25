## 1. Concept and context

The binomial asset-pricing model provides a powerful tool to understand arbitrage pricing theory and probability; Chapter 1 uses it for the first purpose and Chapter 2 takes up the second (Section 1.1, p. 1). Section 1.1 considers the simplest binomial model, with only one period. A derivative security is priced by replicating it with a portfolio of the stock and the money market account, and the resulting price depends on the set of possible stock price moves (the values of $`u`$ and $`d`$) but not on how probable these moves are (pp. 1–8).

## 2. Formal definitions

* **$`S_0`$**: Price per share of the stock at time zero, a positive quantity known at time zero (p. 1).
* **$`S_1(H)`$, $`S_1(T)`$**: The two positive values the stock price can take at time one, according to whether the coin toss results in head ($`H`$) or tail ($`T`$) (p. 1).
* **$`p`$, $`q`$**: The actual probabilities of head and tail, $`q = 1 - p`$, both assumed positive; the coin need not be fair (p. 1).
* **$`u`$, $`d`$**: The up factor and the down factor, defined by (1.1.1) (p. 2).
* **$`r`$**: The interest rate: one dollar invested in the money market at time zero yields $`1+r`$ dollars at time one, and one dollar borrowed results in a debt of $`1+r`$; the rate for borrowing is the same as for investing. It is almost always true that $`r \ge 0`$, but the mathematics requires only $`r \gt -1`$ (p. 2).
* **Arbitrage**: A trading strategy that begins with no money, has zero probability of losing money, and has a positive probability of making money (p. 2).
* **European call option**: The right but not the obligation to buy one share of the stock at time one for the strike price $`K`$; at time one it is worth $`(S_1 - K)^+`$ (p. 3).
* **Derivative security**: A security that pays some amount $`V_1(H)`$ at time one if the coin toss results in head and a possibly different amount $`V_1(T)`$ if it results in tail. Besides the European call, examples are the European put, which pays $`(K - S_1)^+`$, and the forward contract, whose value at time one is $`S_1 - K`$ (p. 5).
* **$`X_0`$, $`\Delta_0`$**: Initial wealth and number of shares of stock bought at time zero, which leave the cash position $`X_0 - \Delta_0 S_0`$ (p. 5).
* **$`\tilde{p}`$, $`\tilde{q}`$**: The risk-neutral probabilities (1.1.8). They are positive because of (1.1.2) and sum to one, so they can be regarded as probabilities of head and tail, but they are not the actual probabilities $`p`$ and $`q`$ (p. 7).
* **$`V_0`$**: The no-arbitrage price of the derivative security at time zero, given by the risk-neutral pricing formula (1.1.10) (p. 7).

## 3. Key equations

```math
u = \frac{S_1(H)}{S_0}, \quad d = \frac{S_1(T)}{S_0} \quad \text{(1.1.1)}
```

```math
0 < d < 1 + r < u \quad \text{(1.1.2)}
```

```math
X_0 + \Delta_0 \left( \frac{S_1(H)}{1+r} - S_0 \right) = \frac{V_1(H)}{1+r} \quad \text{(1.1.3)}
```

```math
X_0 + \Delta_0 \left( \frac{S_1(T)}{1+r} - S_0 \right) = \frac{V_1(T)}{1+r} \quad \text{(1.1.4)}
```

```math
X_0 + \Delta_0 \left( \frac{1}{1+r} [\tilde{p}S_1(H) + \tilde{q}S_1(T)] - S_0 \right) = \frac{1}{1+r} [\tilde{p}V_1(H) + \tilde{q}V_1(T)] \quad \text{(1.1.5)}
```

```math
S_0 = \frac{1}{1+r} [\tilde{p}S_1(H) + \tilde{q}S_1(T)] \quad \text{(1.1.6)}
```

```math
X_0 = \frac{1}{1+r} [\tilde{p}V_1(H) + \tilde{q}V_1(T)] \quad \text{(1.1.7)}
```

```math
\tilde{p} = \frac{1+r-d}{u-d}, \quad \tilde{q} = \frac{u-1-r}{u-d} \quad \text{(1.1.8)}
```

```math
\Delta_0 = \frac{V_1(H) - V_1(T)}{S_1(H) - S_1(T)} \quad \text{(1.1.9)}
```

```math
V_0 = \frac{1}{1+r} [\tilde{p}V_1(H) + \tilde{q}V_1(T)] \quad \text{(1.1.10)}
```

## 4. Assumptions and domain of validity

* **No-arbitrage condition (1.1.2):** The inequality $`d \gt 0`$ follows from the positivity of the stock prices; the other two inequalities follow from the absence of arbitrage. If $`d \ge 1+r`$, one could borrow from the money market to buy stock, and even in the worst case of a tail the stock would pay off the debt, with a positive probability of being worth strictly more. If $`u \le 1+r`$, one could sell the stock short and invest the proceeds in the money market. Conversely, if (1.1.2) holds there is no arbitrage (Exercise 1.1) (pp. 2–3).
* **Up and down factors:** It is assumed that $`d \lt u`$; if $`d \gt u`$, relabeling the sides of the coin achieves $`d \lt u`$. If $`d = u`$, the stock price at time one is not really random and the model is uninteresting. It is common to have $`d = \frac{1}{u}`$, but the model only needs (1.1.2) (pp. 2–3).
* **Principal assumptions of the replication argument (p. 5):** shares of stock can be subdivided for sale or purchase; the interest rate for investing is the same as the interest rate for borrowing; the purchase price of stock is the same as the selling price (zero bid-ask spread); and at any time the stock can take only two possible values in the next period. All but the last also underlie the Black-Scholes-Merton option-pricing formula. The third is not satisfied in practice: sometimes the bid-ask spread can be ignored because not too much trading is taking place, and in other situations this departure of the model from reality becomes a serious issue. In the Black-Scholes-Merton model, the fourth assumption is replaced by the assumption that the stock price is a geometric Brownian motion.

## 5. Theorems and proof outline

Not covered in this section (Section 1.1 states no theorems: the replication argument is developed through Example 1.1.1 and then for a general derivative security; the first theorem of the chapter is Theorem 1.2.2).

## 6. Exercises in this section

* **Example 1.1.1 (pp. 3–5):** For the one-period model of Figure 1.1.2, $`S_0 = 4`$, $`u = 2`$, $`d = \frac{1}{2}`$ and $`r = \frac{1}{4}`$, so $`S_1(H) = 8`$ and $`S_1(T) = 2`$; the strike price of the European call is $`K = 5`$. Beginning with initial wealth $`X_0 = 1.20`$ and buying $`\Delta_0 = \frac{1}{2}`$ share of stock leaves the cash position $`X_0 - \Delta_0 S_0 = -0.80`$, which at time one becomes $`(1+r)(X_0 - \Delta_0 S_0) = -1`$. The portfolio is worth $`X_1(H) = \frac{1}{2}S_1(H) + (1+r)(X_0 - \Delta_0 S_0) = 3`$ after a head and $`X_1(T) = \frac{1}{2}S_1(T) + (1+r)(X_0 - \Delta_0 S_0) = 0`$ after a tail, the values $`(S_1(H) - 5)^+ = 3`$ and $`(S_1(T) - 5)^+ = 0`$ of the option: the option has been replicated. The initial wealth $`1.20`$ is the no-arbitrage price of the option at time zero. If the option could be sold for $`1.21`$, the seller could invest the excess $`0.01`$ in the money market, replicate the option with the remaining $`1.20`$, and have $`0.0125`$ at time one without risk; if it could be bought for $`1.19`$, reversing the replicating strategy would also give an arbitrage.
* **Exercise 1.1 (p. 20):** Assume in the one-period binomial market of Section 1.1 that both $`H`$ and $`T`$ have positive probability of occurring. Show that condition (1.1.2) precludes arbitrage. In other words, show that if $`X_0 = 0`$ and $`X_1 = \Delta_0 S_1 + (1+r)(X_0 - \Delta_0 S_0)`$, then we cannot have $`X_1`$ strictly positive with positive probability unless $`X_1`$ is strictly negative with positive probability as well, and this is the case regardless of the choice of the number $`\Delta_0`$.
* **Exercise 1.2 (pp. 20–21):** Suppose in the situation of Example 1.1.1 that the option sells for $`1.20`$ at time zero. Consider an agent who begins with wealth $`X_0 = 0`$ and at time zero buys $`\Delta_0`$ shares of stock and $`\Gamma_0`$ options. The numbers $`\Delta_0`$ and $`\Gamma_0`$ can be either positive or negative or zero. This leaves the agent with a cash position of $`-4\Delta_0 - 1.20\Gamma_0`$, invested in the money market if positive and borrowed from it if negative. At time one, the value of the agent's portfolio of stock, option and money market assets is $`X_1 = \Delta_0 S_1 + \Gamma_0 (S_1 - 5)^+ - \frac{5}{4}(4\Delta_0 + 1.20\Gamma_0)`$. Assume that both $`H`$ and $`T`$ have positive probability of occurring. Show that if there is a positive probability that $`X_1`$ is positive, then there is a positive probability that $`X_1`$ is negative. In other words, one cannot find an arbitrage when the time-zero price of the option is $`1.20`$.
* **Exercise 1.3 (p. 21):** In the one-period binomial model of Section 1.1, suppose we want to determine the price at time zero of the derivative security $`V_1 = S_1`$ (i.e., the derivative security pays off the stock price). (This can be regarded as a European call with strike price $`K = 0`$.) What is the time-zero price $`V_0`$ given by the risk-neutral pricing formula (1.1.10)?
* **Exercise 1.6 (Hedging a long position—one period) (p. 21):** Consider a bank that has a long position in the European call written on the stock price in Figure 1.1.2. The call expires at time one and has strike price $`K = 5`$. In Section 1.1, we determined the time-zero price of this call to be $`V_0 = 1.20`$. At time zero, the bank owns this option, which ties up capital $`V_0 = 1.20`$. The bank wants to earn the interest rate $`25\%`$ on this capital until time one (i.e., without investing any more money, and regardless of how the coin tossing turns out, the bank wants to have $`\frac{5}{4} \cdot 1.20 = 1.50`$ at time one, after collecting the payoff from the option (if any) at time one). Specify how the bank's trader should invest in the stock and money markets to accomplish this. (Section 1.1 introduces this exercise and Exercise 1.7: the number of shares of stock held by a long position hedge is the negative of the number determined by (1.1.9), p. 7.)

## 7. Cross-references

* **Section 1.2 (02_multiperiod_model.md):** The one-period replication argument is extended to $`N`$ periods in Theorem 1.2.2; Exercise 1.7 treats the multiperiod version of Exercise 1.6.
* **Chapter 2 (*Probability Theory on Coin Toss Space*):** Takes up the second purpose of the binomial model, probability (p. 1).
* **Volume II, Chapters 4 and 5:** The analogous fact for continuous-time models is that prices of derivative securities depend on the volatility of stock prices but not on their mean rates of growth (p. 8).
* **Exercise 1.9 (19_stochastic_volatility_random_interest_rate.md):** The Chapter 1 exercise on stochastic volatility and random interest rates is transcribed, together with Exercises 2.9 and 3.5, in that card.
