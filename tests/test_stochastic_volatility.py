import pytest
from itertools import product
from binomial_pricer.equity_model import BinomialStockModel
from binomial_pricer.payoffs import LookbackOption, EuropeanPut
from binomial_pricer.engines import PricingEngine
from binomial_pricer.probability_space import CoinTossSpace, PathProbabilitySpace
from binomial_pricer.stochastic_properties import is_martingale
from binomial_pricer.stochastic_volatility import StochasticVolatilityModel


def seqs(n: int) -> list[str]:
    return ["".join(s) for s in product("HT", repeat=n)]


def trees_from_constant_model(model: BinomialStockModel, n_periods: int):
    """Stock and rate trees of a Chapter 1 model, to feed the node-dependent model."""
    stock = {p: model.price_path(p)[-1] for n in range(n_periods + 1) for p in seqs(n)}
    rates = {p: model.r for n in range(n_periods) for p in seqs(n)}
    return stock, rates


@pytest.fixture
def arbitrary_model():
    """
    Three-period model (not from the book) whose up factor, down factor and rate change from
    node to node, so the stock tree does not recombine.
    """
    stock, rates = {"": 10.0}, {}
    for n in range(3):
        for i, prefix in enumerate(seqs(n)):
            r = 0.02 + 0.01 * ((3 * i + n) % 3)
            u = 1.15 + 0.05 * ((i + n) % 3)
            d = 0.85 - 0.03 * (i % 2)
            rates[prefix] = r
            stock[prefix + "H"] = stock[prefix] * u
            stock[prefix + "T"] = stock[prefix] * d
    return StochasticVolatilityModel(stock, rates)


class TestValidation:
    def test_rejects_arbitrage_at_a_single_node(self):
        """Exercise 1.9: 0 < d_n < 1 + r_n < u_n must hold at every node, not only at time zero."""
        stock = {"": 4.0, "H": 8.0, "T": 2.0, "HH": 12.0, "HT": 8.0, "TH": 8.0, "TT": 2.0}
        rates = {"": 0.25, "H": 0.25, "T": 3.0}
        with pytest.raises(ValueError, match="node 'T'"):
            StochasticVolatilityModel(stock, rates)

    def test_rejects_missing_prices_or_rates(self):
        """Exercise 1.9: S_n is needed at every node up to time N and r_n at every node up to time N-1."""
        with pytest.raises(ValueError, match="stock_prices"):
            StochasticVolatilityModel({"": 4.0, "H": 8.0}, {"": 0.1})
        with pytest.raises(ValueError, match="rates"):
            StochasticVolatilityModel({"": 4.0, "H": 8.0, "T": 2.0}, {})

    def test_rejects_non_positive_price(self):
        """Stock prices must be strictly positive."""
        with pytest.raises(ValueError, match="strictly positive"):
            StochasticVolatilityModel({"": 0.0, "H": 8.0, "T": 2.0}, {"": 0.1})

    def test_rejects_zero_periods(self):
        """The model needs at least one period."""
        with pytest.raises(ValueError, match="at least one period"):
            StochasticVolatilityModel({"": 4.0}, {})

    def test_rejects_incomplete_payoff(self, arbitrary_model):
        """Exercise 1.9(i): the payoff V_N must be given on every sequence of N tosses."""
        with pytest.raises(ValueError):
            arbitrary_model.replicate({"HHH": 1.0})


class TestReductionToChapter1:
    def test_constant_parameters_reproduce_pricing_engine(self, base_model):
        """
        With constant u, d, r the node-dependent algorithm of Exercise 1.9 must coincide with
        Theorem 1.2.2 as implemented by PricingEngine, for a path-dependent payoff.
        """
        stock, rates = trees_from_constant_model(base_model, 3)
        model = StochasticVolatilityModel(stock, rates)
        lookback = LookbackOption()
        payoff = {w: lookback.compute(base_model.price_path(w)) for w in seqs(3)}

        result = model.replicate(payoff)
        reference = PricingEngine().price(base_model, lookback, n_periods=3)
        assert result.v0 == pytest.approx(1.376)
        for prefix, value in reference.value_grid.items():
            assert result.value_grid[prefix] == pytest.approx(value)
        for prefix, delta in reference.delta_grid.items():
            assert result.delta_grid[prefix] == pytest.approx(delta)

    def test_constant_parameters_give_independent_tosses(self):
        """With constant u, d, r the risk-neutral measure is that of independent tosses with p_tilde of Eq. (1.1.8)."""
        stock_model = BinomialStockModel(s0=5.0, u=1.4, d=0.8, r=0.1)
        model = StochasticVolatilityModel(*trees_from_constant_model(stock_model, 3))
        p_tilde, _ = stock_model.risk_neutral_prob
        coin_space = CoinTossSpace(n_periods=3, p=p_tilde)
        measure = model.risk_neutral_measure()
        for w in seqs(3):
            assert measure.probability(w) == pytest.approx(coin_space.probability(w))


class TestPricingRoutes:
    def test_three_routes_agree(self, arbitrary_model):
        """
        Replication (Exercise 1.9), the risk-neutral formula with random discounting
        (Exercise 2.9, Eq. 6.2.8) and the Radon-Nikodym route under the actual measure
        (Exercise 3.5) must give the same price at every node, for two different actual measures.
        """
        put = EuropeanPut(strike=10.5)
        payoff = {w: put.compute([arbitrary_model.stock_prices[w]]) for w in seqs(3)}
        replication = arbitrary_model.replicate(payoff)
        risk_neutral = arbitrary_model.interest_rate_model().price_process(payoff)
        actual_measures = [
            CoinTossSpace(n_periods=3, p=0.6),
            PathProbabilitySpace.from_transition_probabilities(
                {p: 0.35 + 0.1 * len(p) + 0.05 * p.count("H") for n in range(3) for p in seqs(n)}),
        ]
        for actual in actual_measures:
            via_z = arbitrary_model.price_process_under_actual_measure(actual, payoff)
            for n in range(4):
                for prefix in seqs(n):
                    assert risk_neutral[n][prefix] == pytest.approx(replication.value_grid[prefix])
                    assert via_z[n][prefix] == pytest.approx(replication.value_grid[prefix])

    def test_replicating_portfolio_hedges_every_node(self, arbitrary_model):
        """Exercise 1.9(ii): X_{n+1} = Delta_n S_{n+1} + (1 + r_n)(X_n - Delta_n S_n) equals V_{n+1} on both branches."""
        payoff = {w: max(arbitrary_model.stock_prices[w] - 10.0, 0.0) for w in seqs(3)}
        result = arbitrary_model.replicate(payoff)
        for n in range(3):
            for prefix in seqs(n):
                x_n, delta = result.value_grid[prefix], result.delta_grid[prefix]
                s_n = arbitrary_model.stock_prices[prefix]
                for toss in "HT":
                    x_next = delta * arbitrary_model.stock_prices[prefix + toss] + (1 + arbitrary_model.rates[prefix]) * (x_n - delta * s_n)
                    assert x_next == pytest.approx(result.value_grid[prefix + toss])

    def test_discounted_stock_is_a_risk_neutral_martingale(self, arbitrary_model):
        """D_n S_n is a martingale under the risk-neutral measure, the defining property of p_tilde_n at each node."""
        discount = arbitrary_model.interest_rate_model().discount_process()
        stock = arbitrary_model.stock_price_process()
        discounted = [{p: discount[n][p] * s for p, s in stock[n].items()} for n in range(4)]
        assert is_martingale(arbitrary_model.risk_neutral_measure(), discounted)

    def test_radon_nikodym_process_is_an_actual_martingale(self, arbitrary_model):
        """Theorem 3.2.1 in this model: Z_n is a martingale under the actual measure, with Z_0 = 1."""
        actual = CoinTossSpace(n_periods=3, p=0.45)
        z_process = arbitrary_model.radon_nikodym_process(actual)
        assert z_process[0][""] == pytest.approx(1.0)
        assert is_martingale(actual, z_process)

    def test_actual_measure_must_match_the_number_of_periods(self, arbitrary_model):
        """Eq. (3.1.1): Z is defined only for measures on the same Omega."""
        with pytest.raises(ValueError):
            arbitrary_model.radon_nikodym_process(CoinTossSpace(n_periods=2, p=0.5))

    def test_node_model_exposes_the_local_parameters(self, arbitrary_model):
        """Exercise 1.9: each node carries its own S_n, u_n, d_n and r_n."""
        node = arbitrary_model.node_model("H")
        assert node.s0 == pytest.approx(arbitrary_model.stock_prices["H"])
        assert node.s0 * node.u == pytest.approx(arbitrary_model.stock_prices["HH"])
        assert node.r == pytest.approx(arbitrary_model.rates["H"])
        with pytest.raises(ValueError):
            arbitrary_model.node_model("HHH")
