## 1. Concept and context

The no-arbitrage pricing methodology of the book is one of two different ways of modeling prices of assets. The other, the capital asset pricing model, is based on balancing supply with demand among investors who have utility functions that convert units of consumption to units of satisfaction. Section 3.3 shows how the mathematical methodology of no-arbitrage pricing can be brought to bear on a problem at the heart of the capital asset pricing model: maximizing the expected utility obtained from investment, where the expectation is computed under the actual probability measure. Solving the problem directly over portfolio processes is unpleasant, because the number of variables $`\Delta_n(\omega)`$ grows exponentially with the number of periods. Lemma 3.3.4 separates the problem into two manageable steps: first, find the optimal terminal wealth $`X_N`$, a static problem solved with the state price density and a Lagrange multiplier; second, construct the portfolio that starts with $`X_0`$ and replicates $`X_N`$, using the algorithm of Theorem 1.2.2 of Chapter 1 (Section 3.3, pp. 70–80).

## 2. Formal definitions

* **Utility function ($`U(x)`$):** A nondecreasing, concave function defined on the set of real numbers. It may take the value $`-\infty`$, but not the value $`+\infty`$. $`U`$ is *strictly concave* if the inequality in (3.3.1) is strict whenever $`x\ne y`$, and it is assumed that $`U`$ is strictly concave everywhere it is finite (p. 71).
* **HARA class ($`U_p(x)`$):** For a number $`p\lt1`$, $`p\ne0`$, and another number $`c\in\mathbb{R}`$:

```math
U_p(x) = \begin{cases} \frac{1}{p}(x-c)^p & \text{if } x > c \\ 0 & \text{if } 0 < p < 1 \text{ and } x = c \\ -\infty & \text{if } p < 0 \text{ and } x = c \\ -\infty & \text{if } x < c \end{cases} \quad \text{(p. 71)}
```

  For these functions, the *index of absolute risk aversion* $`-\frac{U''(x)}{U'(x)}`$ is the hyperbolic function $`\frac{1-p}{x-c}`$ for $`x\gt c`$. This class of functions is called the HARA (hyperbolic absolute risk aversion) class (p. 71).
* **Logarithmic utility ($`U_0(x)`$):** The HARA function corresponding to $`p=0`$ is

```math
U_0(x) = \begin{cases} \ln(x-c) & \text{if } x > c \\ -\infty & \text{if } x \le c \end{cases} \quad \text{(p. 71)}
```

* **Problem 3.3.1 (Optimal investment) (p. 72):** Given $`X_0`$, find an adapted portfolio process $`\Delta_0,\Delta_1,\dots,\Delta_{N-1}`$ that maximizes $`\mathbb{E}U(X_N)`$ (3.3.2) subject to the wealth equation $`X_{n+1}=\Delta_nS_{n+1}+(1+r)(X_n-\Delta_nS_n)`$, $`n=0,1,\dots,N-1`$. The expectation in (3.3.2) is computed using the actual probability measure $`\mathbb{P}`$.
* **Problem 3.3.3 (pp. 75–76):** Given $`X_0`$, find a random variable $`X_N`$ (without regard to a portfolio process) that maximizes $`\mathbb{E}U(X_N)`$ (3.3.18) subject to $`\tilde{\mathbb{E}}\frac{X_N}{(1+r)^N}=X_0`$ (3.3.19).
* **Problem 3.3.5 (p. 79):** List the $`M=2^N`$ possible coin toss sequences as $`\omega^1,\omega^2,\dots,\omega^M`$ (superscripts indicate full sequences of coin tosses), and define $`\zeta_m=\zeta(\omega^m)`$, $`p_m=\mathbb{P}(\omega^m)`$ and $`x_m=X_N(\omega^m)`$. Given $`X_0`$, find a vector $`(x_1,x_2,\dots,x_M)`$ that maximizes $`\sum_{m=1}^{M}p_mU(x_m)`$ subject to $`\sum_{m=1}^{M}p_mx_m\zeta_m=X_0`$.
* **Inverse function $`I`$:** Since $`U`$ is strictly concave everywhere it is finite, its derivative $`U'`$ is decreasing and so has an inverse function, called $`I`$ (p. 79): $`x=I(y)`$ if and only if $`y=U'(x)`$ (Theorem 3.3.6, p. 80).

## 3. Key equations

```math
U(\alpha x + (1-\alpha)y) \ge \alpha U(x) + (1-\alpha)U(y) \quad \text{for every } x,y \in \mathbb{R}, \ \alpha \in (0,1) \quad \text{(3.3.1)}
```

```math
\mathbb{E}U(X_N) \quad \text{(3.3.2)}
```

*(The quantity maximized in Problem 3.3.1, p. 72.)*

```math
X_2(HH) = 6\Delta_1(H) + \frac{15}{4}\Delta_0 + \frac{25}{4} \quad \text{(3.3.3)}
```

```math
X_2(HT) = -6\Delta_1(H) + \frac{15}{4}\Delta_0 + \frac{25}{4} \quad \text{(3.3.4)}
```

```math
X_2(TH) = \frac{3}{2}\Delta_1(T) - \frac{15}{4}\Delta_0 + \frac{25}{4} \quad \text{(3.3.5)}
```

```math
X_2(TT) = -\frac{3}{2}\Delta_1(T) - \frac{15}{4}\Delta_0 + \frac{25}{4} \quad \text{(3.3.6)}
```

```math
\frac{4}{X_2(HH)} + \frac{2}{X_2(HT)} = \frac{2}{X_2(TH)} + \frac{1}{X_2(TT)} \quad \text{(3.3.7)}
```

```math
\frac{2}{X_2(HH)} = \frac{1}{X_2(HT)} \quad \text{(3.3.8)}
```

```math
\frac{2}{X_2(TH)} = \frac{1}{X_2(TT)} \quad \text{(3.3.9)}
```

```math
X_2(HH) = 2X_2(HT) \quad \text{(3.3.10)}
```

```math
X_2(TH) = 2X_2(TT) \quad \text{(3.3.11)}
```

```math
X_2(HT) = 2X_2(TT) \quad \text{(3.3.12)}
```

```math
\Delta_0 = \frac{5}{9}, \quad \Delta_1(H) = \frac{25}{54}, \quad \Delta_1(T) = \frac{25}{27} \quad \text{(3.3.13)}
```

```math
4 = \frac{16}{25}\left[ \frac{1}{4}X_2(HH) + \frac{1}{4}X_2(HT) + \frac{1}{4}X_2(TH) + \frac{1}{4}X_2(TT) \right] \quad \text{(3.3.14)}
```

```math
X_2(HH) = \frac{100}{9}, \ X_2(HT) = \frac{50}{9}, \ X_2(TH) = \frac{50}{9}, \ X_2(TT) = \frac{25}{9} \quad \text{(3.3.15)}
```

```math
\Delta_1(H) = \frac{25}{54}, \ \Delta_1(T) = \frac{25}{27}, \ X_1(H) = \frac{20}{3}, \ X_1(T) = \frac{10}{3}, \ \Delta_0 = \frac{5}{9} \quad \text{(3.3.16)}
```

```math
\tilde{\mathbb{E}}\frac{X_N}{(1+r)^N} = X_0 \quad \text{(3.3.17)}
```

```math
\mathbb{E}U(X_N) \quad \text{(3.3.18)}
```

*(The quantity maximized in Problem 3.3.3, p. 76.)*

```math
\tilde{\mathbb{E}}\frac{X_N}{(1+r)^N} = X_0 \quad \text{(3.3.19)}
```

*(The constraint of Problem 3.3.3, p. 76.)*

```math
\mathbb{E}\frac{Z_N X_N}{(1+r)^N} = X_0 \quad \text{(3.3.19)'}
```

```math
\mathbb{E}\zeta X_N = X_0 \quad \text{(3.3.19)''}
```

```math
\mathbb{E}U(X_N) \le \mathbb{E}U(X_N^*) \quad \text{(3.3.20)}
```

```math
\frac{4}{9}\cdot\frac{9}{25}x_1 + \frac{2}{9}\cdot\frac{18}{25}x_2 + \frac{2}{9}\cdot\frac{18}{25}x_3 + \frac{1}{9}\cdot\frac{36}{25}x_4 = 4 \quad \text{(3.3.21)}
```

```math
\frac{\partial}{\partial x_m}L = p_m U'(x_m) - \lambda p_m \zeta_m = 0, \quad m = 1, 2, \dots, M \quad \text{(3.3.22)}
```

```math
U'(x_m) = \lambda \zeta_m, \quad m = 1, 2, \dots, M \quad \text{(3.3.23)}
```

```math
U'(X_N) = \frac{\lambda Z}{(1+r)^N} \quad \text{(3.3.24)}
```

```math
X_N = I\left( \frac{\lambda Z}{(1+r)^N} \right) \quad \text{(3.3.25)}
```

```math
\mathbb{E}\left[ \frac{Z}{(1+r)^N} I\left( \frac{\lambda Z}{(1+r)^N} \right) \right] = X_0 \quad \text{(3.3.26)}
```

*(Note: (3.3.24)–(3.3.26) are printed in the book using the plain terminal random variable* $`Z`$*, not the subscripted* $`Z_N`$/$`\zeta_N`$ *notation of Section 3.2, even though* $`Z_N=Z`$ *by Definition 3.2.4. They are preserved here exactly as printed rather than harmonized.)*

```math
X_N^* = I\left(\frac{\lambda}{(1+r)^N}Z\right) \quad \text{(3.6.1)}
```

```math
\mathbb{E}U(X_N) \le \mathbb{E}U(X_N^*) \quad \text{(3.6.2)}
```

```math
U(x) - yx \le U(I(y)) - yI(y) \quad \text{for every } x \quad \text{(3.6.3)}
```

```math
\mathbb{E}\left[ \frac{Z}{(1+r)^N} I\left( \frac{\lambda Z}{(1+r)^N} \right) \right] = X_0 \quad \text{(3.6.4)}
```

```math
\sum_{m=1}^{K}\zeta_m p_m = \frac{X_0}{\gamma} \quad \text{(3.6.5)}
```

## 4. Assumptions and domain of validity

* **Completeness of the binomial model:** Lemma 3.3.4 relies on the fact that any random variable $`X_N`$ satisfying (3.3.19) can be regarded as a derivative security and replicated by a portfolio process that starts with $`X_0`$, using the algorithm of Theorem 1.2.2 of Chapter 1 (p. 76). The book notes that many markets are incomplete, that there prices cannot be determined from no-arbitrage considerations alone, and that utility-based models are still the only theoretically defensible way of treating such markets (p. 70).
* **Utility concavity:** $`U`$ is nondecreasing and concave, and strictly concave everywhere it is finite (p. 71); hence $`U'`$ is decreasing and has the inverse function $`I`$ used in (3.3.25) (p. 79). The book uses $`U'`$ without stating the differentiability of $`U`$ as a separate hypothesis. (This is our reading, not a statement of the book.)
* **Strict positivity of probability measures:** The Radon-Nikodým derivative $`Z`$, and hence the state price densities $`\zeta_m`$, are defined only if $`\mathbb{P}(\omega)\gt0`$ and $`\tilde{\mathbb{P}}(\omega)\gt0`$ for every sequence of coin tosses $`\omega`$ (Definition 3.2.4, p. 67).
* **No-arbitrage condition:** Problem 3.3.1 is posed in an $`N`$-period binomial model with the usual parameters $`0\lt d\lt1+r\lt u`$ (p. 72). The expected discounted value of a portfolio process under the risk-neutral measure is always equal to the initial value $`X_0`$ (Corollary 2.4.6 of Chapter 2), which gives (3.3.17) (p. 75).

## 5. Theorems and proof outline

**Lemma 3.3.4 (p. 76):** Suppose $`\Delta_0^*,\Delta_1^*,\dots,\Delta_{N-1}^*`$ is an optimal portfolio process for Problem 3.3.1, and $`X_N^*`$ is the corresponding optimal wealth random variable at time $`N`$. Then $`X_N^*`$ is optimal for Problem 3.3.3. Conversely, suppose $`X_N^*`$ is optimal for Problem 3.3.3. Then there is a portfolio process $`\Delta_0^*,\Delta_1^*,\dots,\Delta_{N-1}^*`$ that starts with initial wealth $`X_0`$ and has value $`X_N^*`$ at time $`N`$, and this portfolio process is optimal for Problem 3.3.1.

*Proof outline:*

1. **Forward direction:** assume $`\Delta_0^*,\dots,\Delta_{N-1}^*`$ is optimal for Problem 3.3.1 with terminal wealth $`X_N^*`$. Since it is generated by a portfolio starting with initial wealth $`X_0`$, $`X_N^*`$ satisfies (3.3.17), which is (3.3.19).
2. Let $`X_N`$ be any other random variable satisfying (3.3.19). Regard $`X_N`$ as a derivative security; by the risk-neutral pricing formula (2.4.11) of Chapter 2, its time-zero price is $`X_0`$.
3. Using the algorithm of Theorem 1.2.2 of Chapter 1, construct a portfolio process starting with $`X_0`$ whose value at time $`N`$ is $`X_N`$.
4. Since $`X_N^*`$ is an optimal final portfolio random variable for Problem 3.3.1 and $`X_N`$ is another final portfolio random variable, $`\mathbb{E}U(X_N)\le\mathbb{E}U(X_N^*)`$, proving that $`X_N^*`$ is optimal for Problem 3.3.3.
5. **Converse direction:** suppose $`X_N^*`$ is optimal for Problem 3.3.3. Using Theorem 1.2.2 again, construct a portfolio process $`\Delta_0^*,\dots,\Delta_{N-1}^*`$ that begins with initial wealth $`X_0`$ and whose value at time $`N`$ is $`X_N^*`$.
6. For any other portfolio process starting with $`X_0`$ and leading to wealth $`X_N`$ at time $`N`$, $`X_N`$ satisfies (3.3.17), which is (3.3.19), and since $`X_N^*`$ is optimal for Problem 3.3.3, $`\mathbb{E}U(X_N)\le\mathbb{E}U(X_N^*)`$ (3.3.20), which establishes the optimality of $`X_N^*`$ in Problem 3.3.1.

**Theorem 3.3.6 (p. 80):** The solution of Problem 3.3.1 can be found by first solving equation (3.3.26) for $`\lambda`$, then computing $`X_N`$ by (3.3.25), and finally using $`X_N`$ in the algorithm of Theorem 1.2.2 of Chapter 1 to determine the optimal portfolio process $`\Delta_0,\Delta_1,\dots,\Delta_{N-1}`$ and the corresponding portfolio value process $`X_1,X_2,\dots,X_N`$. The function $`I`$ appearing in (3.3.26) is the functional inverse of the derivative $`U'`$ of the utility function $`U`$ in Problem 3.3.1; i.e., $`x=I(y)`$ if and only if $`y=U'(x)`$.

*(The book states this theorem as a summary of the preceding derivation rather than proving it separately; the outline below recaps that derivation, pp. 78–80.)*

1. By Lemma 3.3.4, Problem 3.3.1 is replaced by Problem 3.3.3, a search over terminal wealth random variables.
2. Using the state price density, the constraint (3.3.19) is written as (3.3.19)' and (3.3.19)'', and Problem 3.3.3 is reformulated over the $`M=2^N`$ coin toss sequences as Problem 3.3.5.
3. Form the Lagrangian $`L=\sum_{m=1}^{M}p_mU(x_m)-\lambda\left(\sum_{m=1}^{M}p_mx_m\zeta_m-X_0\right)`$ and differentiate to obtain the Lagrange multiplier equations (3.3.22).
4. These reduce to $`U'(x_m)=\lambda\zeta_m`$ (3.3.23), which is rewritten as $`U'(X_N)=\lambda Z/(1+r)^N`$ (3.3.24).
5. Invert $`U'`$ via $`I`$ to get $`X_N=I(\lambda Z/(1+r)^N)`$ (3.3.25).
6. Substitute $`X_N`$ into (3.3.19)' to obtain (3.3.26), which determines the multiplier $`\lambda`$; then replicate $`X_N`$ with the algorithm of Theorem 1.2.2.

## 6. Exercises in this section

* **Example 3.3.2 (Two-period optimal investment under log utility) (pp. 72–75; continued pp. 77–78):** In the two-period model of Figure 3.3.1 ($`S_0=4`$, $`S_1(H)=8`$, $`S_1(T)=2`$, $`S_2(HH)=16`$, $`S_2(HT)=S_2(TH)=4`$, $`S_2(TT)=1`$, $`r=1/4`$), with actual probabilities $`\mathbb{P}(HH)=4/9`$, $`\mathbb{P}(HT)=2/9`$, $`\mathbb{P}(TH)=2/9`$, $`\mathbb{P}(TT)=1/9`$, an agent begins with $`X_0=4`$ and chooses $`\Delta_0`$, $`\Delta_1(H)`$ and $`\Delta_1(T)`$ to maximize $`\mathbb{E}\ln X_2`$. In the first method, the wealth at time two is written as (3.3.3)–(3.3.6); setting the partial derivatives of $`\mathbb{E}\ln X_2`$ equal to zero gives (3.3.7)–(3.3.9), and cross multiplying gives the three linear equations (3.3.10)–(3.3.12). Substituting (3.3.3)–(3.3.6) into them and solving the resulting three linear equations in three unknowns leads to (3.3.13). The second method adds a fourth equation, (3.3.14), provided by Corollary 2.4.6 of Chapter 2, solves (3.3.10)–(3.3.12) and (3.3.14) for $`X_2`$ (3.3.15), and then finds $`\Delta_1(H)`$, $`\Delta_1(T)`$, $`X_1(H)`$, $`X_1(T)`$ and $`\Delta_0`$ by the algorithm of Theorem 1.2.2 (3.3.16). In the continuation (pp. 77–78), the Radon-Nikodým derivative is $`Z(HH)=9/16`$, $`Z(HT)=Z(TH)=9/8`$, $`Z(TT)=9/4`$, giving the state price densities $`\zeta_1=\zeta(HH)=9/25`$, $`\zeta_2=\zeta(HT)=18/25`$, $`\zeta_3=\zeta(TH)=18/25`$, $`\zeta_4=\zeta(TT)=36/25`$; Problem 3.3.3 becomes the maximization of $`\sum_{m=1}^{4}p_m\ln x_m`$ subject to the constraint (3.3.21), and the Lagrange multiplier equations give $`\frac{1}{\lambda}=4`$ and reproduce (3.3.15).

* **Exercise 3.6 (p. 85):** Consider Problem 3.3.1 in an $`N`$-period binomial model with the utility function $`U(x)=\ln x`$. Show that the optimal wealth process corresponding to the optimal portfolio process is given by $`X_n = X_0/\zeta_n`$, $`n=0,1,\dots,N`$, where $`\zeta_n`$ is the state price density process defined in (3.2.7).

* **Exercise 3.7 (p. 85):** Consider Problem 3.3.1 in an $`N`$-period binomial model with the utility function $`U(x)=\frac{1}{p}x^p`$, where $`p\lt1`$, $`p\ne0`$. Show that the optimal wealth at time $`N`$ is $`X_N = \frac{X_0(1+r)^N Z^{\frac{1}{p-1}}}{\mathbb{E}\left[Z^{\frac{p}{p-1}}\right]}`$, where $`Z`$ is the Radon-Nikodým derivative of $`\tilde{\mathbb{P}}`$ with respect to $`\mathbb{P}`$.

* **Exercise 3.8 (pp. 85–86):** The Lagrange Multiplier Theorem used in the solution of Problem 3.3.5 has hypotheses that were not verified in the solution of that problem: even when the gradient of the constraint function, the vector $`(p_1\zeta_1,\dots,p_m\zeta_m)`$, is not the zero vector, the theorem does not guarantee that there is an optimal solution, and the solution to the Lagrange multiplier equations (3.3.22) may in fact minimize the expected utility, or be neither a maximizer nor a minimizer. This exercise outlines a different method for verifying that the random variable given by (3.3.25), now called $`X_N^*`$ as in (3.6.1), where $`\lambda`$ is the solution of equation (3.3.26), maximizes the expected utility. With $`X_N`$ an arbitrary (not necessarily optimal) random variable satisfying (3.3.19), we must show (3.6.2).
1. Fix $`y\gt0`$, and show that the function of $`x`$ given by $`U(x)-yx`$ is maximized by $`y=I(x)`$. Conclude (3.6.3). (The book prints "maximized by $`y=I(x)`$"; since $`I`$ is the inverse of $`U'`$ and the maximization is over $`x`$ for fixed $`y`$, the maximizer is $`x=I(y)`$, which is also the point that appears on the right-hand side of (3.6.3). This correction is our reading, not one stated in the book.)
2. In (3.6.3), replace the dummy variable $`x`$ by the random variable $`X_N`$ and replace the dummy variable $`y`$ by the random variable $`\frac{\lambda Z}{(1+r)^N}`$. Take expectations of both sides and use (3.3.19) and (3.3.26) to conclude that (3.6.2) holds.

* **Exercise 3.9 (Maximizing probability of reaching a goal) (Kulldorff, Heath) (pp. 86–87):** A wealthy investor provides a small amount of money $`X_0`$ for you to use to prove the effectiveness of your investment scheme over the next $`N`$ periods. You are permitted to invest in the $`N`$-period binomial model, subject to the condition that the value of your portfolio is never allowed to be negative. If at time $`N`$ the value of your portfolio $`X_N`$ is at least $`\gamma`$, a positive constant specified by the investor, then you will be given a large amount of money to manage. Therefore, the problem is to maximize $`\mathbb{P}(X_N \ge \gamma)`$, where $`X_N`$ is generated by a portfolio process beginning with the initial wealth $`X_0`$ and where the value $`X_n`$ of the portfolio satisfies $`X_n\ge0`$, $`n=1,2,\dots,N`$. In the way that Problem 3.3.1 was reformulated as Problem 3.3.3, this problem may be reformulated as: maximize $`\mathbb{P}(X_N\ge\gamma)`$ subject to $`\tilde{\mathbb{E}}\frac{X_N}{(1+r)^N}=X_0`$, $`X_n\ge0`$, $`n=1,2,\dots,N`$.
1. Show that if $`X_N\ge0`$, then $`X_n\ge0`$ for all $`n`$.
2. Consider the function $`U(x)=0`$ if $`0\le x\lt\gamma`$, $`U(x)=1`$ if $`x\ge\gamma`$. Show that for each fixed $`y\gt0`$, we have $`U(x)-yx \le U(I(y))-yI(y)`$ for all $`x\ge0`$, where $`I(y)=\gamma`$ if $`0\lt y\le\frac{1}{\gamma}`$ and $`I(y)=0`$ if $`y\gt\frac{1}{\gamma}`$.
3. Assume there is a solution $`\lambda`$ to the equation (3.6.4). Following the argument of Exercise 3.8, show that the optimal $`X_N`$ is given by $`X_N^*=I\left(\frac{\lambda Z}{(1+r)^N}\right)`$.
4. As was done to obtain Problem 3.3.5, list the $`M=2^N`$ possible coin toss sequences, labeling them $`\omega^1,\dots,\omega^M`$, and define $`\zeta_m=\zeta(\omega^m)`$, $`p_m=\mathbb{P}(\omega^m)`$. However, here list these sequences in ascending order of $`\zeta_m`$, i.e., label the coin toss sequences so that $`\zeta_1\le\zeta_2\le\dots\le\zeta_M`$. Show that the assumption that there is a solution $`\lambda`$ to (3.6.4) is equivalent to assuming that for some positive integer $`K`$ we have $`\zeta_K\lt\zeta_{K+1}`$ and (3.6.5).
5. Show that $`X_N^*`$ is given by $`X_N(\omega^m)=\gamma`$ if $`m\le K`$, and $`X_N(\omega^m)=0`$ if $`m\ge K+1`$.

## 7. Cross-references

* **Theorem 1.2.2 (Chapter 1, p. 12):** The multiperiod replication algorithm, used both in the proof of Lemma 3.3.4 and as the final step of Theorem 3.3.6.
* **Corollary 2.4.6 (Chapter 2, p. 41):** The expected discounted value of a portfolio process under the risk-neutral measure equals its initial value (2.4.8), used to write (3.3.14) and (3.3.17).
* **Theorem 2.2.5 (Chapter 2, p. 30):** Jensen's inequality, used "upside down" for a concave utility function, $`\mathbb{E}U(X)\le U(\mathbb{E}X)`$, to motivate risk aversion (p. 71).
* **Theorem 2.4.7 (Chapter 2, p. 42):** The risk-neutral pricing formula (2.4.11), used in the proof of Lemma 3.3.4 to price an arbitrary terminal wealth as a derivative security.
* **Theorem 3.2.7 (Section 3.2, pp. 69–70):** Defines the state price density process $`\zeta_n=Z_n/(1+r)^n`$ (3.2.7), used in Exercise 3.6.
