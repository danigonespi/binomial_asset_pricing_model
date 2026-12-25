## 1. Concept and context

Exercise 1.8 introduces an Asian option, which is like a European call except that its payoff is based on the average stock price rather than the final stock price (Section 1.6, p. 22). The exercise asks to price it with functions $`v_n(s, y)`$ of the current stock price and the sum of the stock prices to date, in the spirit of the computational reduction of Section 1.3, where the lookback option of Example 1.3.2 was priced with functions $`v_n(s, m)`$ of the stock price and its maximum to date.

## 2. Formal definitions

* **$`S_0`$, $`u`$, $`d`$, $`r`$**: The parameters of the three-period model: $`S_0 = 4`$, $`u = 2`$, $`d = \frac{1}{2}`$ (Example 1.2.1) and $`r = \frac{1}{4}`$, so that $`\tilde{p} = \tilde{q} = \frac{1}{2}`$ (p. 22).
* **$`K`$**: Strike price, $`K = 4`$.
* **$`Y_n`$**: For $`n = 0, 1, 2, 3`$, the sum of the stock prices between times zero and $`n`$ (p. 22).
* **$`v_n(s, y)`$**: The price of the Asian option at time $`n`$ if $`S_n = s`$ and $`Y_n = y`$ (p. 22).
* **$`\delta_n(s, y)`$**: The number of shares of stock that should be held by the replicating portfolio at time $`n`$ if $`S_n = s`$ and $`Y_n = y`$ (p. 22).

## 3. Key equations

*(Note: The author does not assign equation numbers within this exercise. The formulas printed in the problem statement are presented with the exact notation.)*

```math
Y_n = \sum_{k=0}^n S_k
```

```math
v_3(s, y) = \left(\frac{1}{4}y - 4\right)^+
```

## 4. Assumptions and domain of validity

* **Model:** The three-period model of Example 1.2.1 ($`S_0 = 4`$, $`u = 2`$, $`d = \frac{1}{2}`$), with the interest rate $`r = \frac{1}{4}`$ taken in the exercise, which satisfies $`0 \lt d \lt 1 + r \lt u`$ (p. 22).
* **State variables:** The exercise describes the price at time $`n`$ through the pair $`(S_n, Y_n)`$: $`v_n(s, y)`$ is the price if $`S_n = s`$ and $`Y_n = y`$, and the payoff at time three is a function of $`Y_3`$ (p. 22).

## 5. Theorems and proof outline

Not covered in this section (being an exercise, it does not introduce theorems or proofs of its own).

## 6. Exercises in this section

* **Exercise 1.8 (Asian option) (p. 22):** Consider the three-period model of Example 1.2.1, with $`S_0 = 4`$, $`u = 2`$, $`d = \frac{1}{2}`$, and take the interest rate $`r = \frac{1}{4}`$, so that $`\tilde{p} = \tilde{q} = \frac{1}{2}`$. For $`n = 0, 1, 2, 3`$, define $`Y_n = \sum_{k=0}^n S_k`$ to be the sum of the stock prices between times zero and $`n`$. Consider an Asian call option that expires at time three and has strike $`K = 4`$ (i.e., whose payoff at time three is $`\left(\frac{1}{4}Y_3 - 4\right)^+`$). This is like a European call, except the payoff of the option is based on the average stock price rather than the final stock price. Let $`v_n(s, y)`$ denote the price of this option at time $`n`$ if $`S_n = s`$ and $`Y_n = y`$. In particular, $`v_3(s, y) = \left(\frac{1}{4}y - 4\right)^+`$.
1. Develop an algorithm for computing $`v_n`$ recursively. In particular, write a formula for $`v_n`$ in terms of $`v_{n+1}`$.
2. Apply the algorithm developed in (i) to compute $`v_0(4, 4)`$, the price of the Asian option at time zero.
3. Provide a formula for $`\delta_n(s, y)`$, the number of shares of stock that should be held by the replicating portfolio at time $`n`$ if $`S_n = s`$ and $`Y_n = y`$.

## 7. Cross-references

* **Example 1.2.1 (02_multiperiod_model.md):** The three-period stock price tree used by the exercise.
* **Section 1.3 (03_computational_reduction.md):** The state reduction of Example 1.3.2, where the lookback option is priced with functions $`v_n(s, m)`$; the exercise applies the same idea with the sum $`Y_n`$ in place of the maximum $`M_n`$.
* **Section 2.5 (08_markov_processes.md):** Exercise 2.13 considers an $`N`$-period Asian option with payoff $`f\big(\frac{1}{N+1}\sum_{n=0}^N S_n\big)`$ and shows that $`(S_n, Y_n)`$ is Markov, and Exercise 2.14 treats an Asian option whose average starts at time $`M+1`$.
