## 1. Concept and context

The amount of computation required by a naive implementation of the pricing algorithm of Theorem 1.2.2 grows exponentially with the number of periods: binomial models used in practice often have 100 or more periods, and there are $`2^{100} \approx 10^{30}`$ possible outcomes for a sequence of 100 coin tosses, so an algorithm that begins by tabulating $`2^{100}`$ values of $`V_{100}`$ is not computationally practical (p. 15). Fortunately, the algorithm can usually be organized in a computationally efficient manner, by writing the price of the derivative security as a function of a few variables, such as the current stock price or the stock price and its maximum to date, instead of the whole sequence of coin tosses. Section 1.3 illustrates this with two examples (Section 1.3, pp. 15–18).

## 2. Formal definitions

* **$`v_n(s)`$**: In Example 1.3.1, the price of the put at time $`n`$ if the stock price at time $`n`$ is $`s`$; the price process is related to it by $`V_n = v_n(S_n)`$ (pp. 15–17).
* **$`M_n`$**: The maximum stock price to date, $`M_n = \max_{0 \le k \le n} S_k`$ (p. 17).
* **$`v_n(s, m)`$**: In Example 1.3.2, the value of the lookback option at time $`n`$ if $`S_n = s`$ and $`M_n = m`$ (p. 17).
* **$`m \vee (2s)`$**: The maximum of $`m`$ and $`2s`$ (p. 17).
* **$`\delta_n(s)`$, $`\delta_n(s, m)`$**: The number of shares of stock that should be held by the replicating portfolio at time $`n`$ if the stock price is $`s`$ (and the maximum stock price to date is $`m`$) (pp. 16, 18).

## 3. Key equations

The only numbered equation of Section 1.3 is the step of the algorithm of Theorem 1.2.2 at time two in Example 1.3.1 (p. 16):

```math
V_2(\omega_1\omega_2) = \frac{2}{5}\big[V_3(\omega_1\omega_2H) + V_3(\omega_1\omega_2T)\big] \quad \text{(1.3.1)}
```

*Unnumbered formulas in the text (Examples 1.3.1 and 1.3.2, where* $`S_0 = 4`$, $`u = 2`$, $`d = \frac{1}{2}`$, $`r = \frac{1}{4}`$):

In terms of $`v_2(s)`$, (1.3.1) takes the form (p. 16):

```math
v_2(s) = \frac{2}{5}\Big[v_3(2s) + v_3\big(\tfrac{1}{2}s\big)\Big]
```

The number of shares held by the replicating portfolio at time $`n = 0, 1, 2`$, the analogue of formula (1.2.17) (p. 16):

```math
\delta_n(s) = \frac{v_{n+1}(2s) - v_{n+1}(\frac{1}{2}s)}{2s - \frac{1}{2}s}
```

The algorithm of Theorem 1.2.2 rewritten in terms of the functions $`v_n(s, m)`$ (p. 17):

```math
v_n(s, m) = \frac{2}{5}\Big[v_{n+1}\big(2s, m \vee (2s)\big) + v_{n+1}\big(\tfrac{1}{2}s, m\big)\Big]
```

The number of shares held by the replicating portfolio at time $`n = 0, 1, 2`$ if the stock price is $`s`$ and the maximum stock price to date is $`m`$ (p. 18):

```math
\delta_n(s, m) = \frac{v_{n+1}(2s, m \vee (2s)) - v_{n+1}(\frac{1}{2}s, m)}{2s - \frac{1}{2}s}
```

## 4. Assumptions and domain of validity

* **Example 1.3.1:** The price of the put at any time $`n`$ is a function of the stock price $`S_n`$ at that time and does not otherwise depend on the coin tosses, which permits the functions $`v_n`$ with $`V_n = v_n(S_n)`$ (p. 17).
* **Example 1.3.2:** A similar reduction is often possible when the price of the option depends on the stock price path rather than just the current stock price; for the lookback option the price at each time can be written as a function of the stock price $`S_n`$ and the maximum stock price $`M_n`$ to date (p. 17).
* **Computational gain:** If the put of Example 1.3.1 expired after 100 periods, the argument of $`V_{100}`$ would range over the $`2^{100}`$ possible outcomes of the coin tosses, whereas the argument of $`v_{100}`$ would range over the 101 possible stock prices at time 100 (p. 16).

## 5. Theorems and proof outline

Not covered in this section (Section 1.3 introduces no new theorems; it organizes the algorithm of Theorem 1.2.2 in a computationally efficient manner).

## 6. Exercises in this section

*(Section 1.3 has no exercises of its own. The exercise closest to it, Exercise 1.8 on the Asian option, is transcribed in 04_asian_option.md. The two examples of the section are transcribed below.)*

* **Example 1.3.1 (pp. 15–16):** In the model with $`S_0 = 4`$, $`u = 2`$, $`d = \frac{1}{2}`$ and $`r = \frac{1}{4}`$, so that $`\tilde{p} = \tilde{q} = \frac{1}{2}`$, consider a European put with strike price $`K = 5`$ expiring at time three, whose payoff is $`V_3 = (5 - S_3)^+`$. The payoff can be tabulated as $`V_3(HHH) = 0`$, $`V_3(HHT) = V_3(HTH) = V_3(THH) = 0`$, $`V_3(HTT) = V_3(THT) = V_3(TTH) = 3`$, $`V_3(TTT) = 4.50`$, but only four stock prices are possible at time three:\
$`v_3(32) = 0, \quad v_3(8) = 0, \quad v_3(2) = 3, \quad v_3(.50) = 4.50.`$\
$`v_2(16) = \frac{2}{5}\big[v_3(32) + v_3(8)\big] = 0`$, $`\quad v_2(4) = \frac{2}{5}\big[v_3(8) + v_3(2)\big] = 1.20`$, $`\quad v_2(1) = \frac{2}{5}\big[v_3(2) + v_3(.50)\big] = 3`$.\
$`v_1(8) = \frac{2}{5}\big[v_2(16) + v_2(4)\big] = 0.48`$, $`\quad v_1(2) = \frac{2}{5}\big[v_2(4) + v_2(1)\big] = 1.68`$.\
$`v_0(4) = \frac{2}{5}\big[v_1(8) + v_1(2)\big] = 0.864`$.
* **Example 1.3.2 (pp. 17–18):** Consider the lookback option of Example 1.2.4, with payoff $`M_3 - S_3`$. At time three there are six possible pairs of values for $`(S_3, M_3)`$, namely $`(32, 32)`$, $`(8, 16)`$, $`(8, 8)`$, $`(2, 8)`$, $`(2, 4)`$, $`(.50, 4)`$, and $`v_3(s, m)`$ is the payoff of the option at time three if $`S_3 = s`$ and $`M_3 = m`$:\
$`v_3(32, 32) = 0, \quad v_3(8, 16) = 8, \quad v_3(8, 8) = 0, \quad v_3(2, 8) = 6, \quad v_3(2, 4) = 2, \quad v_3(.50, 4) = 3.50.`$\
$`v_2(16, 16) = \frac{2}{5}\big[v_3(32, 32) + v_3(8, 16)\big] = 3.20`$, $`\quad v_2(4, 8) = \frac{2}{5}\big[v_3(8, 8) + v_3(2, 8)\big] = 2.40`$.\
$`v_2(4, 4) = \frac{2}{5}\big[v_3(8, 8) + v_3(2, 4)\big] = 0.80`$, $`\quad v_2(1, 4) = \frac{2}{5}\big[v_3(2, 4) + v_3(.50, 4)\big] = 2.20`$.\
$`v_1(8, 8) = \frac{2}{5}\big[v_2(16, 16) + v_2(4, 8)\big] = 2.24`$, $`\quad v_1(2, 4) = \frac{2}{5}\big[v_2(4, 4) + v_2(1, 4)\big] = 1.20`$.\
$`v_0(4, 4) = \frac{2}{5}\big[v_1(8, 8) + v_1(2, 4)\big] = 1.376`$.\
(The book prints $`v_2(16, 16) = \frac{2}{5}[v_3(32, 32) + v_2(8, 16)]`$ and $`v_1(2, 4) = \frac{2}{5}[v_1(4, 4) + v_1(1, 4)]`$ (p. 17); by the algorithm above the time indices on the right-hand side must be $`v_3(8, 16)`$ and $`v_2(4, 4)`$, $`v_2(1, 4)`$. These corrections are our reading, not ones stated in the book.)

## 7. Cross-references

* **Theorem 1.2.2 (02_multiperiod_model.md):** The algorithm that Section 1.3 organizes efficiently; (1.3.1) is its step at time two, and $`\delta_n(s)`$, $`\delta_n(s, m)`$ are the analogues of (1.2.17).
* **Example 1.2.4 (02_multiperiod_model.md):** Example 1.3.2 recomputes the lookback option of Example 1.2.4 with the functions $`v_n(s, m)`$ and obtains the same price $`1.376`$.
* **Exercise 1.8 (04_asian_option.md):** The Asian option, priced with the functions $`v_n(s, y)`$ of the stock price and the sum of the stock prices to date.
* **Section 2.5 (08_markov_processes.md):** Markov processes and Theorem 2.5.8 give the probabilistic framework for prices written as functions $`v_n`$ of a few state variables.
