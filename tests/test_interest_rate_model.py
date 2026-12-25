import math
import pytest
from itertools import product
from binomial_pricer.equity_model import BinomialStockModel
from binomial_pricer.payoffs import EuropeanCall
from binomial_pricer.engines import PricingEngine
from binomial_pricer.probability_space import CoinTossSpace, PathProbabilitySpace
from binomial_pricer.stochastic_properties import is_martingale
from binomial_pricer.interest_rate_model import (
    BinomialInterestRateModel,
    ho_lee_rates,
    black_derman_toy_rates,
    head_count_security_prices,
)


def seqs(n: int) -> list[str]:
    return ["".join(s) for s in product("HT", repeat=n)]


def assert_martingale_up_to(space, process):
    """M_n = E_n[M_{n+1}] for n = 0, ..., len(process) - 2, for processes that stop before N."""
    for n in range(len(process) - 1):
        expected = space.conditional_expectation(process[n + 1], n)
        for prefix, value in process[n].items():
            assert value == pytest.approx(expected[prefix])


@pytest.fixture
def arbitrary_model():
    """
    Four-period model (not from the book) with nonindependent tosses and path-dependent,
    non-recombining rates; R_2(TT) is negative, which Eq. (6.2.1) allows.
    """
    p_heads, rates = {}, {}
    for n in range(4):
        for i, prefix in enumerate(seqs(n)):
            p_heads[prefix] = 0.3 + 0.1 * ((7 * i + 3 * n) % 5)
            rates[prefix] = 0.01 + 0.03 * ((5 * i + n) % 4)
    rates["TT"] = -0.02
    return BinomialInterestRateModel(rates, PathProbabilitySpace.from_transition_probabilities(p_heads))


def constant_rate_model(r: float, n_periods: int, p_tilde: float) -> BinomialInterestRateModel:
    return BinomialInterestRateModel.from_head_count_rates(lambda n, k: r, n_periods, p_tilde=p_tilde)


class TestValidation:
    def test_rejects_missing_rate(self):
        """Section 6.2: R_n must be given for every sequence of n tosses, n = 0, ..., N-1."""
        measure = PathProbabilitySpace.from_coin_toss_space(CoinTossSpace(n_periods=2, p=0.5))
        with pytest.raises(ValueError, match="missing"):
            BinomialInterestRateModel({"": 0.05, "H": 0.06}, measure)

    def test_rejects_rate_violating_eq_6_2_1(self):
        """Eq. (6.2.1): R_n > -1 at every node; R_n = -1 itself must be rejected."""
        measure = PathProbabilitySpace.from_coin_toss_space(CoinTossSpace(n_periods=2, p=0.5))
        with pytest.raises(ValueError, match=r"6\.2\.1"):
            BinomialInterestRateModel({"": 0.05, "H": 0.06, "T": -1.0}, measure)

    def test_rejects_zero_period_measure(self):
        """The interest rate model needs at least one period."""
        with pytest.raises(ValueError, match="at least one period"):
            BinomialInterestRateModel({}, PathProbabilitySpace({"": 1.0}))

    def test_rates_cannot_be_mutated_from_outside(self):
        """The model copies its rates, so later changes to the input dictionary do not leak in."""
        rates = {"": 0.05, "H": 0.06, "T": 0.04}
        model = BinomialInterestRateModel(rates, PathProbabilitySpace.from_coin_toss_space(CoinTossSpace(2, 0.5)))
        rates["H"] = 0.5
        assert model.rates["H"] == pytest.approx(0.06)

    def test_head_count_constructor_rejects_invalid_probability(self):
        """Every path must have positive risk-neutral probability (p. 144), so p_tilde must lie in (0, 1)."""
        with pytest.raises(ValueError):
            BinomialInterestRateModel.from_head_count_rates(lambda n, k: 0.05, 3, p_tilde=1.0)


class TestDiscountProcess:
    def test_recursion_of_eq_6_2_2(self, arbitrary_model):
        """D_0 = 1 and D_{n+1} = D_n / (1 + R_n) (Eq. 6.2.2)."""
        discount = arbitrary_model.discount_process()
        assert discount[0] == {"": 1.0}
        for n in range(arbitrary_model.n_periods):
            for w in seqs(n + 1):
                assert discount[n + 1][w] == pytest.approx(discount[n][w[:-1]] / (1 + arbitrary_model.rates[w[:-1]]))

    def test_d_n_depends_only_on_the_first_n_minus_1_tosses(self, arbitrary_model):
        """p. 145: D_n is known one period in advance."""
        discount = arbitrary_model.discount_process()
        for n in range(1, arbitrary_model.n_periods + 1):
            for prefix in seqs(n - 1):
                assert discount[n][prefix + "H"] == discount[n][prefix + "T"]


class TestBondPrices:
    def test_bond_is_worth_its_face_value_at_maturity(self, arbitrary_model):
        """Definition 6.2.4 (p. 150): B_{m,m} = 1."""
        for m in range(arbitrary_model.n_periods + 1):
            assert all(b == pytest.approx(1.0) for b in arbitrary_model.bond_price(m, m).values())

    def test_remark_6_2_9_one_period_bond(self, arbitrary_model):
        """Remark 6.2.9: B_{n,n+1} = 1 / (1 + R_n)."""
        for n in range(arbitrary_model.n_periods):
            bond = arbitrary_model.bond_price(n, n + 1)
            for prefix, value in bond.items():
                assert value == pytest.approx(1 / (1 + arbitrary_model.rates[prefix]))

    def test_definition_6_2_4_directly(self, arbitrary_model):
        """Eq. (6.2.4): B_{n,m} = E_n[D_m / D_n], with the ratio built as a random variable of m tosses."""
        discount = arbitrary_model.discount_process()
        for m in range(arbitrary_model.n_periods + 1):
            for n in range(m + 1):
                ratio = {w: discount[m][w] / discount[n][w[:n]] for w in seqs(m)}
                direct = arbitrary_model.measure.conditional_expectation(ratio, n)
                bond = arbitrary_model.bond_price(n, m)
                for prefix in bond:
                    assert bond[prefix] == pytest.approx(direct[prefix])

    def test_remark_6_2_5_discounted_bond_is_martingale(self, arbitrary_model):
        """Remark 6.2.5: D_n B_{n,m}, n = 0, ..., m, is a martingale under the risk-neutral measure."""
        discount = arbitrary_model.discount_process()
        for m in range(1, arbitrary_model.n_periods + 1):
            process = [{p: discount[n][p] * b for p, b in arbitrary_model.bond_price(n, m).items()} for n in range(m + 1)]
            assert_martingale_up_to(arbitrary_model.measure, process)
            if m == arbitrary_model.n_periods:
                assert is_martingale(arbitrary_model.measure, process)

    def test_positive_rates_keep_bonds_below_face_value(self):
        """p. 143: with positive interest rates a zero-coupon bond is worth less than its face value before maturity."""
        model = BinomialInterestRateModel.from_head_count_rates(ho_lee_rates([0.03, 0.02, 0.025], [0.01, 0.02]), 3)
        prices = [model.bond_price(0, m)[""] for m in range(4)]
        assert prices[0] == pytest.approx(1.0)
        assert all(prices[m + 1] < prices[m] < 1.0 + 1e-12 for m in range(3))

    def test_constant_rate_reduces_to_deterministic_discounting(self):
        """With a constant rate r, B_{n,m} = (1+r)^-(m-n) and every yield equals r."""
        r = 0.07
        model = constant_rate_model(r, 3, p_tilde=0.3)
        for m in range(4):
            for n in range(m + 1):
                assert all(b == pytest.approx((1 + r) ** -(m - n)) for b in model.bond_price(n, m).values())
        for m in range(1, 4):
            assert model.zero_coupon_yield(m) == pytest.approx(r)

    def test_yield_definition(self, arbitrary_model):
        """p. 145: 1 / B_{0,m} = (1 + y_m)^m."""
        for m in range(1, arbitrary_model.n_periods + 1):
            y = arbitrary_model.zero_coupon_yield(m)
            assert (1 + y) ** m == pytest.approx(1 / arbitrary_model.bond_price(0, m)[""])

    def test_invalid_maturities_raise(self, arbitrary_model):
        """Eq. (6.2.4) is defined for 0 <= n <= m <= N, and the yield for 1 <= m <= N."""
        with pytest.raises(ValueError):
            arbitrary_model.bond_price(3, 2)
        with pytest.raises(ValueError):
            arbitrary_model.bond_price(0, 5)
        with pytest.raises(ValueError):
            arbitrary_model.zero_coupon_yield(0)


class TestPriceProcess:
    def test_terminal_value_and_martingale_property(self, arbitrary_model):
        """Eq. (6.2.8): V_N = payoff, and D_n V_n is a martingale under the risk-neutral measure."""
        payoff = {w: float(w.count("H")) ** 2 - 1.0 for w in seqs(4)}
        prices = arbitrary_model.price_process(payoff)
        assert prices[4] == pytest.approx(payoff)
        discount = arbitrary_model.discount_process()
        discounted = [{p: discount[n][p] * v for p, v in prices[n].items()} for n in range(5)]
        assert is_martingale(arbitrary_model.measure, discounted)

    def test_constant_rate_matches_chapter_1_engine(self):
        """
        With a constant rate and independent tosses, Eq. (6.2.8) must reproduce the
        backward induction of Chapter 1 (Eq. 1.2.16) at every node.
        """
        stock = BinomialStockModel(s0=10.0, u=1.3, d=0.8, r=0.05)
        p_tilde, _ = stock.risk_neutral_prob
        model = constant_rate_model(stock.r, 3, p_tilde=p_tilde)
        call = EuropeanCall(strike=10.0)
        payoff = {w: call.compute(stock.price_path(w)) for w in seqs(3)}

        prices = model.price_process(payoff)
        engine = PricingEngine().price(stock, call, n_periods=3)
        for n in range(4):
            for prefix, value in prices[n].items():
                assert value == pytest.approx(engine.value_grid[prefix])

    def test_theorem_6_2_6_discounted_wealth_is_martingale(self, arbitrary_model):
        """
        Theorem 6.2.6 and Eq. (6.2.7): for arbitrary positions Delta_{n,m} in bonds of every
        maturity (depending only on the first n tosses), the wealth of Eq. (6.2.6) satisfies
        D_n X_n martingale and E[D_n X_n] = X_0.
        """
        model = arbitrary_model
        big_n = model.n_periods
        bonds = {(n, m): model.bond_price(n, m) for m in range(big_n + 1) for n in range(m + 1)}

        def delta(n: int, m: int, prefix: str) -> float:
            return 0.5 * (m - n) - 0.3 * prefix.count("H") + 0.2 * (n % 2)

        wealth = [{"": 1.7}]
        for n in range(big_n):
            level = {}
            for prefix in seqs(n):
                x_n = wealth[n][prefix]
                in_bonds = sum(delta(n, m, prefix) * bonds[(n, m)][prefix] for m in range(n + 1, big_n + 1))
                for toss in "HT":
                    w = prefix + toss
                    level[w] = (delta(n, n + 1, prefix)
                                + sum(delta(n, m, prefix) * bonds[(n + 1, m)][w] for m in range(n + 2, big_n + 1))
                                + (1 + model.rates[prefix]) * (x_n - in_bonds))
            wealth.append(level)

        discount = model.discount_process()
        discounted = [{p: discount[n][p] * x for p, x in wealth[n].items()} for n in range(big_n + 1)]
        assert is_martingale(model.measure, discounted)
        for n in range(big_n + 1):
            assert model.measure.expectation(discounted[n]) == pytest.approx(1.7)

    def test_invalid_payoffs_raise(self, arbitrary_model):
        """Eq. (6.2.8) needs V_m on every sequence of a single length m <= N."""
        with pytest.raises(ValueError):
            arbitrary_model.price_process({})
        with pytest.raises(ValueError):
            arbitrary_model.price_process({"HH": 1.0, "HT": 0.0})


class TestCouponBond:
    def test_eq_6_2_9_both_sides(self, arbitrary_model):
        """Eq. (6.2.9): sum_k C_k B_{n,k} = E_n[sum_k C_k D_k / D_n], the right side computed without bond prices."""
        coupons = [0.0, 0.05, 0.05, 0.05, 1.05]
        discount = arbitrary_model.discount_process()
        for n in range(len(coupons)):
            lhs = arbitrary_model.coupon_bond_price(coupons, n)
            rhs = {prefix: 0.0 for prefix in seqs(n)}
            for k in range(n, len(coupons)):
                e_k = arbitrary_model.measure.conditional_expectation({w: coupons[k] * d for w, d in discount[k].items()}, n)
                for prefix in rhs:
                    rhs[prefix] += e_k[prefix] / discount[n][prefix]
            for prefix in lhs:
                assert lhs[prefix] == pytest.approx(rhs[prefix])

    def test_zero_coupon_bond_is_a_special_case(self, arbitrary_model):
        """p. 153: C_0 = ... = C_{m-1} = 0 and C_m = 1 gives the zero-coupon bond of Definition 6.2.4."""
        assert arbitrary_model.coupon_bond_price([0.0, 0.0, 1.0], 1) == pytest.approx(arbitrary_model.bond_price(1, 2))

    def test_invalid_arguments_raise(self, arbitrary_model):
        """Eq. (6.2.9) needs at least the payment C_0 and 0 <= n <= m <= N."""
        with pytest.raises(ValueError):
            arbitrary_model.coupon_bond_price([], 0)
        with pytest.raises(ValueError):
            arbitrary_model.coupon_bond_price([0.0, 1.0], 2)


class TestHedgeWithBond:
    def test_hedge_reproduces_the_price_process(self, arbitrary_model):
        """
        For a payoff at time 3 in the four-period model, hedging each step with the bond maturing at 4
        reproduces V_{n+1} on both branches through Eq. (6.2.6) and starts from V_n (Eq. 6.2.8).
        """
        payoff = {w: max(arbitrary_model.rates[w[:2]] - 0.02, 0.0) + 0.1 * w.count("T") for w in seqs(3)}
        prices = arbitrary_model.price_process(payoff)
        for n in range(3):
            hedge = arbitrary_model.hedge_with_bond(prices[n + 1], n, 4)
            bond_next = arbitrary_model.bond_price(n + 1, 4)
            for prefix in seqs(n):
                assert hedge.value[prefix] == pytest.approx(prices[n][prefix])
                for toss in "HT":
                    x_next = hedge.delta[prefix] * bond_next[prefix + toss] + (1 + arbitrary_model.rates[prefix]) * hedge.money_market[prefix]
                    assert x_next == pytest.approx(prices[n + 1][prefix + toss])

    def test_bond_maturing_next_period_cannot_hedge(self, arbitrary_model):
        """B_{n+1,n+1} = 1 on both branches, so the (n+1)-maturity bond cannot hedge a risky target."""
        with pytest.raises(ValueError, match="cannot hedge"):
            arbitrary_model.hedge_with_bond({"H": 1.0, "T": 0.0}, 0, 1)

    def test_riskless_target_needs_no_bonds(self, arbitrary_model):
        """If the target is the same on both branches, Delta = 0 and the money market alone replicates it."""
        hedge = arbitrary_model.hedge_with_bond({w: 2.0 for w in seqs(2)}, 1, 2)
        for prefix in seqs(1):
            assert hedge.delta[prefix] == 0.0
            assert hedge.money_market[prefix] == pytest.approx(2.0 / (1 + arbitrary_model.rates[prefix]))

    def test_invalid_arguments_raise(self, arbitrary_model):
        """Exercise 6.4 hedge: requires n+1 <= m <= N and the targets on every sequence of n+1 tosses."""
        with pytest.raises(ValueError):
            arbitrary_model.hedge_with_bond({"H": 1.0, "T": 0.0}, 0, 0)
        with pytest.raises(ValueError):
            arbitrary_model.hedge_with_bond({"H": 1.0}, 0, 2)


class TestHeadCountSecurityPrices:
    def generic_rates(self, n: int, k: int) -> float:
        return 0.02 + 0.01 * n - 0.005 * k

    def test_recursion_matches_risk_neutral_pricing(self):
        """Exercise 6.7: psi_n(k) = E[D_n 1{#H = k}], recomputed with Eq. (6.2.8) on the full tree."""
        n_periods = 4
        psi = head_count_security_prices(self.generic_rates, n_periods)
        model = BinomialInterestRateModel.from_head_count_rates(self.generic_rates, n_periods)
        for n in range(n_periods + 1):
            assert len(psi[n]) == n + 1
            for k in range(n + 1):
                indicator = {w: 1.0 if w.count("H") == k else 0.0 for w in seqs(n)}
                assert psi[n][k] == pytest.approx(model.price_process(indicator)[0][""])

    def test_prices_add_up_to_the_zero_coupon_bond(self):
        """Paying 1 whatever the number of heads is the zero-coupon bond: sum_k psi_n(k) = B_{0,n}."""
        psi = head_count_security_prices(self.generic_rates, 4)
        model = BinomialInterestRateModel.from_head_count_rates(self.generic_rates, 4)
        for n in range(5):
            assert sum(psi[n]) == pytest.approx(model.bond_price(0, n)[""])

    def test_constant_rate_gives_binomial_weights(self):
        """Exercise 6.7 with a constant rate r: psi_n(k) = C(n, k) 2^(-n) (1+r)^(-n)."""
        r = 0.04
        psi = head_count_security_prices(lambda n, k: r, 5)
        for n in range(6):
            for k in range(n + 1):
                assert psi[n][k] == pytest.approx(math.comb(n, k) * 0.5 ** n / (1 + r) ** n)

    def test_edge_cases(self):
        """Exercise 6.7: psi_0(0) = 1, and a negative number of periods is rejected."""
        assert head_count_security_prices(self.generic_rates, 0) == [[1.0]]
        with pytest.raises(ValueError):
            head_count_security_prices(self.generic_rates, -1)


class TestRateConstructors:
    def test_ho_lee_rates(self):
        """Example 6.4.4: r_n(k) = a_n + b_n k."""
        r = ho_lee_rates([0.05, 0.045, 0.04], [0.01, 0.02])
        assert r(0, 0) == pytest.approx(0.05)
        assert r(1, 1) == pytest.approx(0.055)
        assert r(2, 2) == pytest.approx(0.08)

    def test_black_derman_toy_rates(self):
        """Example 6.5.5: r_n(k) = a_n b_n^k."""
        r = black_derman_toy_rates([0.05, 0.04, 0.03], [1.5, 2.0])
        assert r(0, 0) == pytest.approx(0.05)
        assert r(1, 1) == pytest.approx(0.06)
        assert r(2, 2) == pytest.approx(0.12)

    def test_calibration_lengths_are_checked(self):
        """Examples 6.4.4 and 6.5.5: the calibration constants are a = (a_0, ..., a_{N-1}) and b = (b_1, ..., b_{N-1})."""
        with pytest.raises(ValueError, match="b_1"):
            ho_lee_rates([0.05, 0.04], [0.01, 0.01])
        with pytest.raises(ValueError):
            black_derman_toy_rates([], [])

    def test_nodes_out_of_range_raise(self):
        """r_n(k) is defined only for 0 <= n < N and 0 <= k <= n."""
        r = ho_lee_rates([0.05, 0.045], [0.01])
        with pytest.raises(ValueError):
            r(2, 0)
        with pytest.raises(ValueError):
            r(1, 2)

    def test_head_count_model_recombines_in_the_number_of_heads(self):
        """Exercise 6.7 setting: R_n depends only on #H, and every path of the Ho-Lee model has probability 1/8."""
        model = BinomialInterestRateModel.from_head_count_rates(ho_lee_rates([0.05, 0.045, 0.04], [0.01, 0.01]), 3)
        assert model.rates["HT"] == model.rates["TH"]
        assert model.measure.probability("HTH") == pytest.approx(1 / 8)
