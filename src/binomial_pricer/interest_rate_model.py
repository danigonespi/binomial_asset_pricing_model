import math
from collections.abc import Callable
from dataclasses import dataclass
from itertools import product

from .probability_space import CoinTossSpace, PathProbabilitySpace
from .lattice import RecombiningLattice


def _sequences(n: int) -> list[str]:
    """All 2^n sequences of n coin tosses, from HH...H to TT...T (the empty sequence if n = 0)."""
    return ["".join(seq) for seq in product("HT", repeat=n)]


@dataclass
class BondHedge:
    """
    One-step hedge at time n, node by node (Exercise 6.4): hold delta[prefix]
    zero-coupon bonds maturing at m and money_market[prefix] in the money
    market, for a total value[prefix] = delta * B_{n,m} + money_market.
    """
    delta: dict[str, float]
    money_market: dict[str, float]
    value: dict[str, float]


@dataclass(frozen=True)
class BinomialInterestRateModel:
    """
    Binomial model for interest rates, built directly under the risk-neutral
    measure (Section 6.2, pp. 144-150). rates[omega_1 ... omega_n] is the
    interest rate R_n(omega_1 ... omega_n) that applies between times n and
    n+1, for every sequence of length 0 <= n <= N-1, and measure is the
    risk-neutral measure on the 2^N sequences of N tosses, under which the
    tosses need not be independent.
    """
    rates: dict[str, float]
    measure: PathProbabilitySpace

    def __post_init__(self) -> None:
        """
        Validates that R_n is given at every node and satisfies Eq. (6.2.1).
        """
        n_periods = self.measure.n_periods
        if n_periods < 1:
            raise ValueError(f"The model needs at least one period (N={n_periods}).")

        expected = {prefix for n in range(n_periods) for prefix in _sequences(n)}
        received = set(self.rates)
        if received != expected:
            raise ValueError(
                f"rates must contain R_n for every sequence of length 0..{n_periods - 1} "
                f"(missing={sorted(expected - received)}, unexpected={sorted(received - expected)})."
            )
        for prefix, r in self.rates.items():
            if not r > -1.0:
                raise ValueError(f"Eq. (6.2.1) requires R_n > -1 (R_{len(prefix)}('{prefix}')={r}).")

        object.__setattr__(self, "rates", dict(self.rates))

    @classmethod
    def from_head_count_rates(cls, r: Callable[[int, int], float], n_periods: int,
                              p_tilde: float = 0.5) -> "BinomialInterestRateModel":
        """
        Model in which R_n(omega_1 ... omega_n) = r_n(#H(omega_1 ... omega_n)) and
        the tosses are independent with risk-neutral probability p_tilde of a
        head: the setting of Exercise 6.7 (p. 175), where p_tilde = 1/2, shared by
        the Ho-Lee (Example 6.4.4) and Black-Derman-Toy (Example 6.5.5) models.
        """
        rates = {prefix: r(n, prefix.count("H")) for n in range(n_periods) for prefix in _sequences(n)}
        measure = PathProbabilitySpace.from_coin_toss_space(CoinTossSpace(n_periods=n_periods, p=p_tilde))
        return cls(rates, measure)

    @property
    def n_periods(self) -> int:
        """
        Number N of periods, that of the risk-neutral measure.
        """
        return self.measure.n_periods

    def _check_maturity(self, n: int, m: int) -> None:
        if not (0 <= n <= m <= self.n_periods):
            raise ValueError(f"Times must satisfy 0 <= n <= m <= N (n={n}, m={m}, N={self.n_periods}).")

    def discount_process(self) -> list[dict[str, float]]:
        """
        Discount process D_0, ..., D_N, with D_n keyed by the first n tosses,
        although it depends on only the first n-1 of them (p. 145).
        Uses Eq. (6.2.2).
        """
        process = [{"": 1.0}]
        for n in range(1, self.n_periods + 1):
            previous = process[n - 1]
            process.append({w: previous[w[:-1]] / (1.0 + self.rates[w[:-1]]) for w in _sequences(n)})
        return process

    def bond_price(self, n: int, m: int) -> dict[str, float]:
        """
        Price B_{n,m} at time n of the zero-coupon bond paying 1 at maturity m,
        for 0 <= n <= m <= N. Uses Eq. (6.2.4), evaluated through Eq. (6.2.5)
        as B_{n,m} = E_n[D_m] / D_n; for n = 0 it reduces to Eq. (6.2.3).
        """
        self._check_maturity(n, m)
        discount = self.discount_process()
        expected = self.measure.conditional_expectation(discount[m], n)
        return {prefix: expected[prefix] / discount[n][prefix] for prefix in expected}

    def bond_price_process(self, m: int) -> list[dict[str, float]]:
        """
        Price process B_{0,m}, ..., B_{m,m} of the m-maturity zero-coupon bond
        (Definition 6.2.4).
        """
        self._check_maturity(0, m)
        return [self.bond_price(n, m) for n in range(m + 1)]

    def zero_coupon_yield(self, m: int) -> float:
        """
        Yield y_m of the m-maturity zero-coupon bond, 1 <= m <= N, defined by
        1/B_{0,m} = (1+y_m)^m (unnumbered formula, p. 145).
        """
        if not (1 <= m <= self.n_periods):
            raise ValueError(f"The maturity must satisfy 1 <= m <= N (m={m}, N={self.n_periods}).")
        return (1.0 / self.bond_price(0, m)[""]) ** (1.0 / m) - 1.0

    def price_process(self, payoff: dict[str, float]) -> list[dict[str, float]]:
        """
        Risk-neutral price process V_0, ..., V_m of a derivative security paying
        V_m at time m, where V_m depends on only the first m tosses (keys of
        length m, 0 <= m <= N). Uses Eq. (6.2.8).
        """
        if not payoff:
            raise ValueError("The payoff must not be empty.")
        m = len(next(iter(payoff)))
        if set(payoff) != set(_sequences(m)) or m > self.n_periods:
            raise ValueError(f"The payoff must be given on every sequence of a single length m <= N={self.n_periods}.")

        discount = self.discount_process()
        discounted_payoff = {w: discount[m][w] * payoff[w] for w in payoff}
        process = []
        for n in range(m + 1):
            expected = self.measure.conditional_expectation(discounted_payoff, n)
            process.append({prefix: expected[prefix] / discount[n][prefix] for prefix in expected})
        return process

    def coupon_bond_price(self, coupons: list[float], n: int) -> dict[str, float]:
        """
        Price at time n of the coupon-paying bond with nonrandom payments
        coupons = [C_0, ..., C_m], after C_0, ..., C_{n-1} have been paid and
        before C_n is paid: sum_{k=n}^m C_k B_{n,k}, the left-hand side of
        Eq. (6.2.9).
        """
        if not coupons:
            raise ValueError("At least one payment C_0 is required.")
        m = len(coupons) - 1
        self._check_maturity(n, m)

        price = {prefix: 0.0 for prefix in _sequences(n)}
        for k in range(n, m + 1):
            bond = self.bond_price(n, k)
            for prefix in price:
                price[prefix] += coupons[k] * bond[prefix]
        return price

    def hedge_with_bond(self, values_next: dict[str, float], n: int, m: int) -> BondHedge:
        """
        One-step hedge between times n and n+1 using the money market and the
        zero-coupon bond maturing at m, with n+1 <= m <= N (Exercise 6.4). At
        each node the agent holds Delta_{n,m} bonds and the cash
        X_n - Delta_{n,m} B_{n,m}, chosen so that the wealth equation (6.2.6),
        restricted to this single bond, gives X_{n+1} = values_next on both
        branches. values_next holds the target V_{n+1} (keys of length n+1).
        Raises ValueError at a node where B_{n+1,m}(...H) = B_{n+1,m}(...T) but
        the targets differ, since that bond cannot hedge the next toss there.
        """
        if not (0 <= n < self.n_periods and n + 1 <= m <= self.n_periods):
            raise ValueError(f"Times must satisfy 0 <= n < N and n+1 <= m <= N (n={n}, m={m}, N={self.n_periods}).")
        if set(values_next) != set(_sequences(n + 1)):
            raise ValueError(f"values_next must be given on every sequence of {n + 1} tosses.")

        bond_now = self.bond_price(n, m)
        bond_next = self.bond_price(n + 1, m)
        delta, money_market, value = {}, {}, {}

        for prefix in _sequences(n):
            v_h, v_t = values_next[prefix + "H"], values_next[prefix + "T"]
            b_h, b_t = bond_next[prefix + "H"], bond_next[prefix + "T"]

            if math.isclose(b_h, b_t, rel_tol=1e-12, abs_tol=1e-12):
                if not math.isclose(v_h, v_t, rel_tol=1e-9, abs_tol=1e-12):
                    raise ValueError(
                        f"The bond maturing at m={m} cannot hedge the toss after '{prefix}' at time n={n}: "
                        f"B_{n + 1},{m} = {b_h:.6g} on both branches, but the targets are {v_h:.6g} and {v_t:.6g}."
                    )
                delta_n = 0.0
            else:
                delta_n = (v_h - v_t) / (b_h - b_t)

            cash = (v_h - delta_n * b_h) / (1.0 + self.rates[prefix])
            delta[prefix] = delta_n
            money_market[prefix] = cash
            value[prefix] = delta_n * bond_now[prefix] + cash

        return BondHedge(delta=delta, money_market=money_market, value=value)


def _check_calibration(a: list[float], b: list[float]) -> None:
    if len(a) < 1:
        raise ValueError("At least the constant a_0 is required.")
    if len(b) != len(a) - 1:
        raise ValueError(f"b must hold b_1, ..., b_{{N-1}}: expected {len(a) - 1} values, got {len(b)}.")


def _check_node(n: int, k: int, n_periods: int) -> None:
    if not (0 <= n < n_periods and 0 <= k <= n):
        raise ValueError(f"Node out of range: need 0 <= n < {n_periods} and 0 <= k <= n (n={n}, k={k}).")


def ho_lee_rates(a: list[float], b: list[float]) -> Callable[[int, int], float]:
    """
    Ho-Lee interest rate r_n(k) = a_n + b_n * k for k heads in the first n tosses
    (Example 6.4.4, p. 165), with a = [a_0, ..., a_{N-1}] and b = [b_1, ..., b_{N-1}];
    no b_0 is needed because #H = 0 at time zero.
    """
    _check_calibration(a, b)

    def r(n: int, k: int) -> float:
        _check_node(n, k, len(a))
        return a[n] + (b[n - 1] * k if n >= 1 else 0.0)

    return r


def black_derman_toy_rates(a: list[float], b: list[float]) -> Callable[[int, int], float]:
    """
    Black-Derman-Toy interest rate r_n(k) = a_n * b_n^k for k heads in the first
    n tosses (Example 6.5.5, p. 172), with a = [a_0, ..., a_{N-1}] and
    b = [b_1, ..., b_{N-1}]; no b_0 is needed because #H = 0 at time zero.
    """
    _check_calibration(a, b)

    def r(n: int, k: int) -> float:
        _check_node(n, k, len(a))
        return a[n] * (b[n - 1] ** k if n >= 1 else 1.0)

    return r


def head_count_security_prices(r: Callable[[int, int], float], n_periods: int) -> list[list[float]]:
    """
    Time-zero prices psi_n(k) = E[D_n V_n(k)], with V_n(k) = 1{#H(omega_1 ... omega_n) = k},
    for n = 0, ..., N and k = 0, ..., n, when R_n = r_n(#H) and p_tilde = q_tilde = 1/2.
    Uses the recursion of Exercise 6.7 (p. 176), starting from psi_0(0) = 1.
    """
    if n_periods < 0:
        raise ValueError(f"n_periods must be non-negative (n_periods={n_periods}).")

    lattice = RecombiningLattice(n_periods)
    psi = [[1.0]]
    for n in range(n_periods):
        previous = psi[n]
        current = []
        for k in range(lattice.num_nodes(n + 1)):
            value = 0.0
            if k >= 1:
                value += previous[k - 1] / (2.0 * (1.0 + r(n, k - 1)))
            if k <= n:
                value += previous[k] / (2.0 * (1.0 + r(n, k)))
            current.append(value)
        psi.append(current)
    return psi
