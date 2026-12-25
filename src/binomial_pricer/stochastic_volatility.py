from dataclasses import dataclass, field
from itertools import product

from .equity_model import BinomialStockModel
from .engines import PricingResult
from .probability_space import CoinTossSpace, PathProbabilitySpace
from .interest_rate_model import BinomialInterestRateModel


def _sequences(n: int) -> list[str]:
    """All 2^n sequences of n coin tosses, from HH...H to TT...T (the empty sequence if n = 0)."""
    return ["".join(seq) for seq in product("HT", repeat=n)]


@dataclass(frozen=True)
class StochasticVolatilityModel:
    """
    Binomial model in which the up factor u_n, the down factor d_n and the
    interest rate r_n may depend on n and on the first n coin tosses
    (Exercise 1.9, pp. 22-23). stock_prices[omega_1 ... omega_n] is S_n for
    every sequence of length 0 <= n <= N, and rates[omega_1 ... omega_n] is
    r_n for every sequence of length 0 <= n <= N-1. The factors are implied by
    the prices, u_n = S_{n+1}(...H) / S_n and d_n = S_{n+1}(...T) / S_n, as in
    the stock dynamics of Exercise 1.9.
    """
    stock_prices: dict[str, float]
    rates: dict[str, float]
    _node_models: dict[str, BinomialStockModel] = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        """
        Validates both trees and the no-arbitrage condition at every node,
        0 < d_n < 1 + r_n < u_n (Exercise 1.9, p. 23), by building the
        one-period BinomialStockModel of each node, which checks Eq. (1.1.2).
        """
        n_periods = max((len(w) for w in self.stock_prices), default=0)
        if n_periods < 1:
            raise ValueError(f"The model needs at least one period (N={n_periods}).")

        expected_prices = {p for n in range(n_periods + 1) for p in _sequences(n)}
        if set(self.stock_prices) != expected_prices:
            raise ValueError(
                f"stock_prices must contain S_n for every sequence of length 0..{n_periods} "
                f"(missing={sorted(expected_prices - set(self.stock_prices))}, "
                f"unexpected={sorted(set(self.stock_prices) - expected_prices)})."
            )
        expected_rates = {p for n in range(n_periods) for p in _sequences(n)}
        if set(self.rates) != expected_rates:
            raise ValueError(
                f"rates must contain r_n for every sequence of length 0..{n_periods - 1} "
                f"(missing={sorted(expected_rates - set(self.rates))}, "
                f"unexpected={sorted(set(self.rates) - expected_rates)})."
            )

        node_models = {}
        for n in range(n_periods):
            for prefix in _sequences(n):
                s = self.stock_prices[prefix]
                if not s > 0:
                    raise ValueError(f"Stock prices must be strictly positive (S_{n}('{prefix}')={s}).")
                try:
                    node_models[prefix] = BinomialStockModel(
                        s0=s,
                        u=self.stock_prices[prefix + "H"] / s,
                        d=self.stock_prices[prefix + "T"] / s,
                        r=self.rates[prefix],
                    )
                except ValueError as err:
                    raise ValueError(f"No-arbitrage condition violated at node '{prefix}' (n={n}): {err}") from err

        object.__setattr__(self, "stock_prices", dict(self.stock_prices))
        object.__setattr__(self, "rates", dict(self.rates))
        object.__setattr__(self, "_node_models", node_models)

    @property
    def n_periods(self) -> int:
        """
        Number N of periods, the length of the longest sequence in stock_prices.
        """
        return max(len(w) for w in self.stock_prices)

    def node_model(self, prefix: str) -> BinomialStockModel:
        """
        One-period model (S_n, u_n, d_n, r_n) at the node reached by the first n
        tosses prefix, for 0 <= n <= N-1.
        """
        if prefix not in self._node_models:
            raise ValueError(f"'{prefix}' is not a node with a following period (N={self.n_periods}).")
        return self._node_models[prefix]

    def stock_price_process(self) -> list[dict[str, float]]:
        """
        Stock price process S_0, ..., S_N, with S_n keyed by the first n tosses.
        """
        return [{p: self.stock_prices[p] for p in _sequences(n)} for n in range(self.n_periods + 1)]

    def risk_neutral_measure(self) -> PathProbabilitySpace:
        """
        Risk-neutral measure of the model (Exercise 2.9(i)): at each node the
        probability of a head is p_tilde_n = (1 + r_n - d_n) / (u_n - d_n), Eq. (1.1.8)
        with the node's own u_n, d_n and r_n, and each path probability is the
        product of these transition probabilities along its links.
        """
        p_heads = {prefix: node.risk_neutral_prob[0] for prefix, node in self._node_models.items()}
        return PathProbabilitySpace.from_transition_probabilities(p_heads)

    def interest_rate_model(self) -> BinomialInterestRateModel:
        """
        The rates r_n under the risk-neutral measure as a Section 6.2 model: its
        discount process D_N = 1 / ((1+r_0)...(1+r_{N-1})) (Eq. 6.2.2) is the random
        discount factor of Exercise 2.9(i), and Eq. (6.2.8) is the risk-neutral
        pricing formula of that exercise.
        """
        return BinomialInterestRateModel(self.rates, self.risk_neutral_measure())

    def _check_payoff(self, payoff: dict[str, float]) -> None:
        if set(payoff) != set(_sequences(self.n_periods)):
            raise ValueError(f"The payoff V_N must be given on every sequence of N={self.n_periods} tosses.")

    def replicate(self, payoff: dict[str, float]) -> PricingResult:
        """
        Price V_n and number of shares Delta_n of the portfolio that replicates a
        derivative security paying V_N (keys of length N), by backward induction
        with the parameters of each node (Exercise 1.9(i)-(ii)): Eq. (1.2.16) with
        p_tilde_n, q_tilde_n and r_n, and Eq. (1.2.17). Values and deltas are
        keyed by the sequence of tosses, as in PricingEngine.
        """
        self._check_payoff(payoff)
        value_grid = dict(payoff)
        delta_grid = {}
        for n in range(self.n_periods - 1, -1, -1):
            for prefix in _sequences(n):
                node = self._node_models[prefix]
                p_tilde, q_tilde = node.risk_neutral_prob
                v_h, v_t = value_grid[prefix + "H"], value_grid[prefix + "T"]
                value_grid[prefix] = (p_tilde * v_h + q_tilde * v_t) / (1.0 + node.r)
                delta_grid[prefix] = (v_h - v_t) / (self.stock_prices[prefix + "H"] - self.stock_prices[prefix + "T"])
        return PricingResult(v0=value_grid[""], delta0=delta_grid[""], value_grid=value_grid, delta_grid=delta_grid)

    def radon_nikodym_process(self, actual: CoinTossSpace | PathProbabilitySpace) -> list[dict[str, float]]:
        """
        Radon-Nikodym derivative process Z_0, ..., Z_N of the risk-neutral measure
        with respect to the actual measure: Z = P_tilde / P (Eq. 3.1.1) and
        Z_n = E_n[Z] under the actual measure (Definition 3.2.4), so that Z_N = Z
        and Z_0 = EZ = 1 (Exercise 3.5(i)-(ii)).
        """
        if actual.n_periods != self.n_periods:
            raise ValueError(f"The actual measure must have N={self.n_periods} periods (got {actual.n_periods}).")
        z = self.risk_neutral_measure().radon_nikodym_derivative(actual)
        return [actual.conditional_expectation(z, n) for n in range(self.n_periods + 1)]

    def price_process_under_actual_measure(self, actual: CoinTossSpace | PathProbabilitySpace,
                                           payoff: dict[str, float]) -> list[dict[str, float]]:
        """
        Price process V_n = E_n[Z_N D_N V_N] / (Z_n D_n), with conditional expectations
        under the actual measure and no use of the risk-neutral one. This is the
        version of Eq. (3.2.6) that Exercise 3.5(iii) prints for N = 2,
        V_1 = (1+r_0)/Z_1 * E_1[Z_2 V_2 / ((1+r_0)(1+r_1))], written for any N with
        the discount process D_n of Eq. (6.2.2).
        """
        self._check_payoff(payoff)
        z_process = self.radon_nikodym_process(actual)
        discount = self.interest_rate_model().discount_process()
        big_n = self.n_periods

        weighted = {w: z_process[big_n][w] * discount[big_n][w] * payoff[w] for w in payoff}
        process = []
        for n in range(big_n + 1):
            expected = actual.conditional_expectation(weighted, n)
            process.append({p: expected[p] / (z_process[n][p] * discount[n][p]) for p in expected})
        return process
