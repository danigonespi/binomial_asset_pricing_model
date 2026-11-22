from itertools import product

from .probability_space import PathProbabilitySpace
from .interest_rate_model import BinomialInterestRateModel


def _sequences(n: int) -> list[str]:
    """All 2^n sequences of n coin tosses, from HH...H to TT...T (the empty sequence if n = 0)."""
    return ["".join(seq) for seq in product("HT", repeat=n)]


def _check_times(model: BinomialInterestRateModel, n: int, m: int, last: int) -> None:
    if not (0 <= n <= m <= last):
        raise ValueError(f"Times must satisfy 0 <= n <= m <= {last} (n={n}, m={m}, N={model.n_periods}).")


def _check_period_count(model: BinomialInterestRateModel, m: int) -> None:
    if not (1 <= m <= model.n_periods):
        raise ValueError(f"The number of periods must satisfy 1 <= m <= N (m={m}, N={model.n_periods}).")


# --- Section 6.3: forwards, forward rates, swaps, caps and floors ---

def forward_price(model: BinomialInterestRateModel, asset: list[dict[str, float]], n: int, m: int) -> dict[str, float]:
    """
    m-forward price For_{n,m} = S_n / B_{n,m} at time n of an asset with price
    process asset = [S_0, S_1, ...], S_k keyed by the first k tosses, for
    0 <= n <= m <= N (Definition 6.3.1). Uses Eq. (6.3.2) (Theorem 6.3.2).
    """
    _check_times(model, n, m, model.n_periods)
    if len(asset) <= n:
        raise ValueError(f"The asset price process must reach time n={n}.")
    bond = model.bond_price(n, m)
    return {prefix: asset[n][prefix] / bond[prefix] for prefix in bond}


def forward_rate(model: BinomialInterestRateModel, n: int, m: int) -> dict[str, float]:
    """
    Forward interest rate F_{n,m} at time n for investing between times m and
    m+1, for 0 <= n <= m <= N-1 (Definition 6.3.4). Uses Eq. (6.3.3).
    """
    _check_times(model, n, m, model.n_periods - 1)
    bond_m = model.bond_price(n, m)
    bond_next = model.bond_price(n, m + 1)
    return {prefix: (bond_m[prefix] - bond_next[prefix]) / bond_next[prefix] for prefix in bond_m}


def rate_payment_price(model: BinomialInterestRateModel, n: int, m: int) -> dict[str, float]:
    """
    No-arbitrage price at time n of the contract that pays R_m at time m+1,
    B_{n,m+1} F_{n,m} = B_{n,m} - B_{n,m+1}, for 0 <= n <= m <= N-1
    (Theorem 6.3.5).
    """
    _check_times(model, n, m, model.n_periods - 1)
    bond_m = model.bond_price(n, m)
    bond_next = model.bond_price(n, m + 1)
    return {prefix: bond_m[prefix] - bond_next[prefix] for prefix in bond_m}


def swap_price(model: BinomialInterestRateModel, K: float, m: int) -> float:
    """
    Time-zero no-arbitrage price Swap_m of the m-period interest rate swap that
    pays K - R_{n-1} at times n = 1, ..., m (Definition 6.3.6), 1 <= m <= N.
    Uses the right-hand side of Eq. (6.3.4) (Theorem 6.3.7).
    """
    _check_period_count(model, m)
    annuity = sum(model.bond_price(0, n)[""] for n in range(1, m + 1))
    return K * annuity - (1.0 - model.bond_price(0, m)[""])


def swap_rate(model: BinomialInterestRateModel, m: int) -> float:
    """
    m-period swap rate SR_m, the fixed rate K that makes Swap_m = 0, for
    1 <= m <= N. Uses the right-hand side of Eq. (6.3.5).
    """
    _check_period_count(model, m)
    annuity = sum(model.bond_price(0, n)[""] for n in range(1, m + 1))
    return (1.0 - model.bond_price(0, m)[""]) / annuity


def _rate_option_price(model: BinomialInterestRateModel, K: float, n: int, sign: float) -> float:
    """Risk-neutral time-zero price (Eq. 6.2.8) of the payment (sign * (R_{n-1} - K))^+ at time n."""
    _check_period_count(model, n)
    payoff = {w: max(sign * (model.rates[w[:-1]] - K), 0.0) for w in _sequences(n)}
    return model.price_process(payoff)[0][""]


def caplet_price(model: BinomialInterestRateModel, K: float, n: int) -> float:
    """
    Time-zero risk-neutral price E[D_n (R_{n-1} - K)^+] of the interest rate
    caplet that pays (R_{n-1} - K)^+ at time n, 1 <= n <= N (Definition 6.3.8):
    the n-th term of Eq. (6.3.7).
    """
    return _rate_option_price(model, K, n, sign=1.0)


def floorlet_price(model: BinomialInterestRateModel, K: float, n: int) -> float:
    """
    Time-zero risk-neutral price E[D_n (K - R_{n-1})^+] of the interest rate
    floorlet that pays (K - R_{n-1})^+ at time n, 1 <= n <= N (Definition 6.3.8):
    the n-th term of Eq. (6.3.8).
    """
    return _rate_option_price(model, K, n, sign=-1.0)


def cap_price(model: BinomialInterestRateModel, K: float, m: int) -> float:
    """
    Time-zero price Cap_m of the m-period interest rate cap, 1 <= m <= N.
    Uses Eq. (6.3.7).
    """
    _check_period_count(model, m)
    return sum(caplet_price(model, K, n) for n in range(1, m + 1))


def floor_price(model: BinomialInterestRateModel, K: float, m: int) -> float:
    """
    Time-zero price Floor_m of the m-period interest rate floor, 1 <= m <= N.
    Uses Eq. (6.3.8).
    """
    _check_period_count(model, m)
    return sum(floorlet_price(model, K, n) for n in range(1, m + 1))


# --- Section 6.4: forward measures ---

def _z_mm(model: BinomialInterestRateModel, m: int) -> dict[str, float]:
    """Z_{m,m} = D_m / B_{0,m} (Eq. 6.4.2), keyed by the first m tosses."""
    _check_period_count(model, m)
    discount_m = model.discount_process()[m]
    b_0m = model.bond_price(0, m)[""]
    return {prefix: d / b_0m for prefix, d in discount_m.items()}


def forward_measure(model: BinomialInterestRateModel, m: int) -> PathProbabilitySpace:
    """
    m-forward measure P^m(omega) = Z_{m,m}(omega) P(omega), with Z_{m,m} = D_m / B_{0,m},
    for 1 <= m <= N (Definition 6.4.1, Eq. (6.4.2)). E^m and E^m_n are the
    expectation and conditional_expectation of the returned space.
    """
    z_mm = _z_mm(model, m)
    return model.measure.change_of_measure({w: z_mm[w[:m]] for w in model.measure.get_omega()})


def forward_radon_nikodym_process(model: BinomialInterestRateModel, m: int) -> list[dict[str, float]]:
    """
    Radon-Nikodym derivative process Z_{n,m} = E_n[Z_{m,m}], n = 0, ..., m, of the
    m-forward measure with respect to the risk-neutral measure. Uses Eq. (6.4.3);
    Eq. (6.4.6) gives its closed form D_n B_{n,m} / B_{0,m}.
    """
    z_mm = _z_mm(model, m)
    return [model.measure.conditional_expectation(z_mm, n) for n in range(m + 1)]


# --- Section 6.5: futures ---

def futures_price(model: BinomialInterestRateModel, asset_at_delivery: dict[str, float]) -> list[dict[str, float]]:
    """
    m-futures price process Fut_{n,m} = E_n[S_m], n = 0, ..., m, where
    asset_at_delivery holds the asset price S_m at the delivery date m (keys of
    length m, 0 <= m <= N). Uses Eq. (6.5.2), the unique process satisfying
    Definition 6.5.1 (Theorem 6.5.2).
    """
    if not asset_at_delivery:
        raise ValueError("The asset price at delivery must not be empty.")
    m = len(next(iter(asset_at_delivery)))
    if m > model.n_periods or set(asset_at_delivery) != set(_sequences(m)):
        raise ValueError(f"S_m must be given on every sequence of a single length m <= N={model.n_periods}.")
    return [model.measure.conditional_expectation(asset_at_delivery, n) for n in range(m + 1)]
