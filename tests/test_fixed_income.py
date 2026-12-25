import pytest
from itertools import product
from binomial_pricer.equity_model import BinomialStockModel
from binomial_pricer.probability_space import PathProbabilitySpace
from binomial_pricer.stochastic_properties import is_martingale
from binomial_pricer.interest_rate_model import BinomialInterestRateModel
from binomial_pricer.fixed_income import (
    forward_price,
    forward_rate,
    rate_payment_price,
    swap_price,
    swap_rate,
    caplet_price,
    floorlet_price,
    cap_price,
    floor_price,
    forward_measure,
    forward_radon_nikodym_process,
    futures_price,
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
def model():
    """Three-period model (not from the book) with nonindependent tosses and non-recombining rates."""
    p_heads = {"": 0.45, "H": 0.6, "T": 0.35, "HH": 0.55, "HT": 0.4, "TH": 0.65, "TT": 0.3}
    rates = {"": 0.03, "H": 0.05, "T": 0.02, "HH": 0.08, "HT": 0.04, "TH": 0.035, "TT": 0.01}
    return BinomialInterestRateModel(rates, PathProbabilitySpace.from_transition_probabilities(p_heads))


def constant_rate_model(r: float, n_periods: int, p_tilde: float) -> BinomialInterestRateModel:
    return BinomialInterestRateModel.from_head_count_rates(lambda n, k: r, n_periods, p_tilde=p_tilde)


class TestForwardPrice:
    def test_forward_contract_has_zero_value_when_initiated(self, model):
        """
        Remark 6.3.3: with K = For_{n,m}, the contract paying S_m - K at time m has risk-neutral
        price zero at time n (Eq. 6.2.8), checked at every node at n = 0 and n = 1.
        The asset is the zero-coupon bond maturing at 3, delivered at m = 2.
        """
        asset = model.bond_price_process(3)
        m = 2
        for n in (0, 1):
            k = forward_price(model, asset, n, m)
            payoff = {w: asset[m][w] - k[w[:n]] for w in seqs(m)}
            value_n = model.price_process(payoff)[n]
            for prefix in value_n:
                assert value_n[prefix] == pytest.approx(0.0, abs=1e-12)

    def test_remark_6_3_3_discounted_value(self, model):
        """Remark 6.3.3: E_n[D_m (S_m - K)] = D_n (S_n - K B_{n,m}) for an arbitrary delivery price K."""
        asset = model.bond_price_process(3)
        discount = model.discount_process()
        K, n, m = 0.9, 1, 2
        lhs = model.measure.conditional_expectation({w: discount[m][w] * (asset[m][w] - K) for w in seqs(m)}, n)
        bond = model.bond_price(n, m)
        for prefix in lhs:
            assert lhs[prefix] == pytest.approx(discount[n][prefix] * (asset[n][prefix] - K * bond[prefix]))

    def test_constant_rate_forward_price_of_a_stock(self):
        """With a constant rate, B_{0,N} = (1+r)^-N, so For_{0,N} = (1+r)^N S_0 (compare Exercise 2.11)."""
        stock = BinomialStockModel(s0=4.0, u=2.0, d=0.5, r=0.25)
        rate_model = constant_rate_model(stock.r, 3, p_tilde=stock.risk_neutral_prob[0])
        asset = [{p: stock.price_path(p)[-1] for p in seqs(n)} for n in range(4)]
        assert forward_price(rate_model, asset, 0, 3)[""] == pytest.approx(1.25 ** 3 * 4.0)

    def test_invalid_times_raise(self, model):
        """Eq. (6.3.2) is defined for 0 <= n <= m <= N, and the asset price must be known at time n."""
        with pytest.raises(ValueError):
            forward_price(model, model.bond_price_process(3), 2, 1)
        with pytest.raises(ValueError):
            forward_price(model, [{"": 1.0}], 1, 2)


class TestForwardRates:
    def test_forward_rate_for_investing_now_is_the_short_rate(self, model):
        """p. 155: F_{m,m} = R_m."""
        for m in range(3):
            for prefix, value in forward_rate(model, m, m).items():
                assert value == pytest.approx(model.rates[prefix])

    def test_theorem_6_3_5_agrees_with_risk_neutral_pricing(self, model):
        """Exercise 6.3: (1/D_n) E_n[D_{m+1} R_m] = B_{n,m} - B_{n,m+1} = B_{n,m+1} F_{n,m}."""
        for m in range(3):
            payoff = {w: model.rates[w[:m]] for w in seqs(m + 1)}
            prices = model.price_process(payoff)
            for n in range(m + 1):
                theorem = rate_payment_price(model, n, m)
                f = forward_rate(model, n, m)
                bond = model.bond_price(n, m + 1)
                for prefix in theorem:
                    assert theorem[prefix] == pytest.approx(prices[n][prefix])
                    assert theorem[prefix] == pytest.approx(bond[prefix] * f[prefix])

    def test_forward_rate_is_a_martingale_under_the_next_forward_measure(self, model):
        """Exercise 6.5(i): F_{n,m}, n = 0, ..., m, is a martingale under P^{m+1}."""
        for m in range(3):
            measure = forward_measure(model, m + 1)
            process = [forward_rate(model, n, m) for n in range(m + 1)]
            assert_martingale_up_to(measure, process)

    def test_invalid_times_raise(self, model):
        """Definition 6.3.4 and Theorem 6.3.5 require 0 <= n <= m <= N-1."""
        with pytest.raises(ValueError):
            forward_rate(model, 0, 3)
        with pytest.raises(ValueError):
            rate_payment_price(model, 2, 1)


class TestSwaps:
    def test_three_expressions_of_the_swap_price(self, model):
        """
        Eq. (6.3.4) right-hand side, its middle expression sum B_{0,n}(K - F_{0,n-1}), and the
        risk-neutral price (6.3.6) E sum D_n (K - R_{n-1}), computed without bond prices.
        """
        discount = model.discount_process()
        for K in (0.0, 0.02, 0.05):
            for m in range(1, 4):
                middle = sum(model.bond_price(0, n)[""] * (K - forward_rate(model, 0, n - 1)[""]) for n in range(1, m + 1))
                risk_neutral = sum(model.measure.expectation({w: discount[n][w] * (K - model.rates[w[:-1]]) for w in seqs(n)})
                                   for n in range(1, m + 1))
                assert swap_price(model, K, m) == pytest.approx(middle)
                assert swap_price(model, K, m) == pytest.approx(risk_neutral)

    def test_swap_rate_makes_the_swap_worthless(self, model):
        """Theorem 6.3.7: Swap_m(SR_m) = 0, and both expressions of Eq. (6.3.5) agree."""
        for m in range(1, 4):
            sr = swap_rate(model, m)
            assert swap_price(model, sr, m) == pytest.approx(0.0, abs=1e-12)
            weighted = sum(model.bond_price(0, n)[""] * forward_rate(model, 0, n - 1)[""] for n in range(1, m + 1))
            assert sr == pytest.approx(weighted / sum(model.bond_price(0, n)[""] for n in range(1, m + 1)))

    def test_one_period_swap_rate_is_the_initial_rate(self, model):
        """With m = 1 the only floating payment is R_0, known at time zero, so SR_1 = R_0."""
        assert swap_rate(model, 1) == pytest.approx(model.rates[""])

    def test_invalid_number_of_periods_raises(self, model):
        """Definition 6.3.6: an m-period swap needs 1 <= m <= N."""
        with pytest.raises(ValueError):
            swap_price(model, 0.05, 0)
        with pytest.raises(ValueError):
            swap_rate(model, 4)


class TestCapsAndFloors:
    def test_swap_plus_cap_equals_floor(self, model):
        """Eq. (6.3.9), from the payoff identity K - R + (R - K)^+ = (K - R)^+ (p. 158)."""
        for K in (0.0, 0.025, 0.04, 0.1):
            for m in range(1, 4):
                assert swap_price(model, K, m) + cap_price(model, K, m) == pytest.approx(floor_price(model, K, m))

    def test_cap_and_floor_coincide_at_the_swap_rate(self, model):
        """p. 158: if K is the m-period swap rate, the cap and the floor have the same price."""
        for m in range(1, 4):
            sr = swap_rate(model, m)
            assert cap_price(model, sr, m) == pytest.approx(floor_price(model, sr, m))

    def test_cap_is_a_sum_of_caplets_and_decreases_with_the_strike(self, model):
        """Eq. (6.3.7): the cap is the sum of its caplets, is non-increasing in K and worthless when K exceeds every rate."""
        strikes = [0.0, 0.02, 0.04, 0.06, 0.2]
        caps = [cap_price(model, K, 3) for K in strikes]
        assert all(caps[i] >= caps[i + 1] for i in range(len(caps) - 1))
        assert caps[-1] == pytest.approx(0.0)
        assert caps[1] == pytest.approx(sum(caplet_price(model, 0.02, n) for n in range(1, 4)))

    def test_deep_in_the_money_floorlet(self, model):
        """With K above every rate, the floorlet pays K - R_{n-1} for sure: its price is K B_{0,n} - (B_{0,n-1} - B_{0,n})."""
        K = 0.5
        for n in range(1, 4):
            expected = K * model.bond_price(0, n)[""] - rate_payment_price(model, 0, n - 1)[""]
            assert floorlet_price(model, K, n) == pytest.approx(expected)


class TestForwardMeasure:
    def test_density_process_closed_form(self, model):
        """Eq. (6.4.3) against Eq. (6.4.6): E_n[Z_{m,m}] = D_n B_{n,m} / B_{0,m}."""
        discount = model.discount_process()
        for m in range(1, 4):
            z = forward_radon_nikodym_process(model, m)
            b_0m = model.bond_price(0, m)[""]
            assert z[0][""] == pytest.approx(1.0)
            for n in range(m + 1):
                bond = model.bond_price(n, m)
                for prefix in z[n]:
                    assert z[n][prefix] == pytest.approx(discount[n][prefix] * bond[prefix] / b_0m)

    def test_theorem_6_4_2_and_eq_6_4_9(self, model):
        """
        Eqs. (6.4.7)-(6.4.9): E^m[V_m] = E[D_m V_m] / B_{0,m} and E^m_n[V_m] = V_n / B_{n,m},
        for an arbitrary payoff, with V_n the risk-neutral price (6.2.8).
        """
        discount = model.discount_process()
        for m in range(1, 4):
            measure = forward_measure(model, m)
            payoff = {w: (1.0 + w.count("H")) * (2.0 - 0.5 * w.count("T")) for w in seqs(m)}
            prices = model.price_process(payoff)
            assert measure.expectation(payoff) == pytest.approx(
                model.measure.expectation({w: discount[m][w] * payoff[w] for w in payoff}) / model.bond_price(0, m)[""])
            for n in range(m + 1):
                lhs = measure.conditional_expectation(payoff, n)
                bond = model.bond_price(n, m)
                for prefix in lhs:
                    assert lhs[prefix] == pytest.approx(prices[n][prefix] / bond[prefix])

    def test_forward_prices_are_forward_measure_martingales(self, model):
        """p. 162: the m-forward price of a nondividend-paying asset is a martingale under P^m."""
        asset = model.bond_price_process(3)
        measure = forward_measure(model, 2)
        process = [forward_price(model, asset, n, 2) for n in range(3)]
        assert_martingale_up_to(measure, process)

    def test_one_period_forward_measure_is_the_risk_neutral_measure(self, model):
        """D_1 is not random, so Z_{1,1} = 1 and P^1 = P."""
        measure = forward_measure(model, 1)
        for w in model.measure.get_omega():
            assert measure.probability(w) == pytest.approx(model.measure.probability(w))

    def test_invalid_maturity_raises(self, model):
        """Definition 6.4.1 requires 1 <= m <= N."""
        with pytest.raises(ValueError):
            forward_measure(model, 0)
        with pytest.raises(ValueError):
            forward_radon_nikodym_process(model, 4)


class TestFutures:
    def test_definition_6_5_1_is_satisfied(self, model):
        """
        Eq. (6.5.2) against Definition 6.5.1: Fut_{m,m} = S_m, and the contract receiving the
        payments Fut_{k+1,m} - Fut_{k,m} has zero risk-neutral value at every time n (Eq. 6.5.1).
        """
        asset = model.bond_price_process(3)
        m = 2
        fut = futures_price(model, asset[m])
        assert fut[m] == pytest.approx(asset[m])
        discount = model.discount_process()
        for n in range(m):
            total = {prefix: 0.0 for prefix in seqs(n)}
            for k in range(n, m):
                payment = {w: discount[k + 1][w] * (fut[k + 1][w] - fut[k][w[:k]]) for w in seqs(k + 1)}
                e_n = model.measure.conditional_expectation(payment, n)
                for prefix in total:
                    total[prefix] += e_n[prefix]
            for prefix in total:
                assert total[prefix] / discount[n][prefix] == pytest.approx(0.0, abs=1e-12)

    def test_futures_price_is_a_risk_neutral_martingale(self, model):
        """Theorem 6.5.2: Fut_{n,m} is a martingale under the risk-neutral measure."""
        asset_3 = {w: 1.0 + 0.1 * w.count("H") for w in seqs(3)}
        assert is_martingale(model.measure, futures_price(model, asset_3))

    def test_corollary_6_5_3_and_remark_6_5_4(self, model):
        """
        For_{0,m} - Fut_{0,m} = (E[D_m S_m] - E D_m E S_m) / E D_m: the two prices coincide exactly
        when D_m and S_m are uncorrelated, and the forward price is lower under negative correlation.
        """
        asset = model.bond_price_process(3)
        discount = model.discount_process()
        for m in (1, 2):
            forward_0 = forward_price(model, asset, 0, m)[""]
            futures_0 = futures_price(model, asset[m])[0][""]
            e_d = model.measure.expectation(discount[m])
            covariance = model.measure.expectation({w: discount[m][w] * asset[m][w] for w in seqs(m)}) \
                - e_d * model.measure.expectation(asset[m])
            assert forward_0 - futures_0 == pytest.approx(covariance / e_d)
            if covariance < -1e-12:
                assert forward_0 < futures_0

    def test_futures_equal_forwards_when_the_rate_is_constant(self):
        """Corollary 6.5.3: with a nonrandom interest rate, For_{0,m} = Fut_{0,m}, for a stock."""
        stock = BinomialStockModel(s0=10.0, u=1.2, d=0.9, r=0.05)
        rate_model = constant_rate_model(stock.r, 3, p_tilde=stock.risk_neutral_prob[0])
        asset = [{p: stock.price_path(p)[-1] for p in seqs(n)} for n in range(4)]
        for m in range(4):
            assert forward_price(rate_model, asset, 0, m)[""] == pytest.approx(futures_price(rate_model, asset[m])[0][""])

    def test_invalid_input_raises(self, model):
        """Eq. (6.5.2): the asset price S_m at delivery must be given on every sequence of m tosses."""
        with pytest.raises(ValueError):
            futures_price(model, {})
        with pytest.raises(ValueError):
            futures_price(model, {"HH": 1.0})
