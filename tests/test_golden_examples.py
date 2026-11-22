import pytest
import math
from itertools import product
import numpy as np
from binomial_pricer.equity_model import BinomialStockModel
from binomial_pricer.payoffs import EuropeanCall, LookbackOption, EuropeanPut, AsianOption, Forward, DelayedAsianOption, Payoff, RunningAveragePut
from binomial_pricer.engines import PricingEngine, ReducedStateEngine
from binomial_pricer.probability_space import CoinTossSpace, PathProbabilitySpace
from binomial_pricer.stochastic_properties import is_martingale, is_markov, is_submartingale, is_supermartingale, is_stopping_time, stop_process
from binomial_pricer.state_prices import radon_nikodym_derivative, state_price_density, price_via_state_prices, radon_nikodym_process, state_price_density_process, price_step_via_state_density_process
from binomial_pricer.optimal_investment import LogUtility, PowerUtility, solve_optimal_investment, solve_goal_probability_maximization
from binomial_pricer.american_engine import AmericanEngine
from binomial_pricer.random_walk import symmetric_random_walk_path, first_passage_time, first_passage_time_mgf, first_passage_time_distribution, first_passage_time_distribution_via_reflection, joint_distribution_walk_and_maximum_asymmetric, joint_distribution_walk_and_maximum_brute_force
from binomial_pricer.perpetual_american import perpetual_put_value, perpetual_call_value, exercise_policy_value
from binomial_pricer.interest_rate_model import BinomialInterestRateModel, ho_lee_rates, black_derman_toy_rates, head_count_security_prices
from binomial_pricer.stochastic_volatility import StochasticVolatilityModel
from binomial_pricer.fixed_income import forward_price, forward_rate, rate_payment_price, caplet_price, cap_price, forward_measure, forward_radon_nikodym_process, futures_price

def test_example_1_1_1(base_model):
    """Example 1.1.1: call strike=5 -> V0=1.20, Delta0=0.5."""
    result = PricingEngine().price(base_model, EuropeanCall(strike=5.0), n_periods=1)
    assert result.v0 == pytest.approx(1.20)
    assert result.delta0 == pytest.approx(0.5)

def test_exercise_1_3_derivative_equals_stock(base_model):
    """Exercise 1.3: V1=S1 (call strike=0) -> V0 must equal s0 exactly."""
    result = PricingEngine().price(base_model, EuropeanCall(strike=0.0), n_periods=1)
    assert result.v0 == pytest.approx(base_model.s0)
    assert result.delta0 == pytest.approx(1.0)

@pytest.mark.parametrize("delta0, gamma0", [(1.0, 1.0), (-2.0, 3.0), (0.5, -1.5), (10.0, -4.0)])
def test_exercise_1_2_no_arbitrage_at_fair_price(delta0, gamma0):
    """
    Exercise 1.2: at the fair price 1.20 (which coincides with V0 from Example (1.1.1),
    any portfolio of Delta0 shares + Gamma0 options yields exactly opposite X1(H) and
    X1(T) -- if one is positive the other is negative, never both >= 0 with one > 0.
    Verified for several arbitrary combinations of Delta0, Gamma0, not just one.
    """
    S1_H, S1_T, r, option_price = 8.0, 2.0, 0.25, 1.20
    cash = -4 * delta0 - option_price * gamma0
    X1_H = delta0 * S1_H + gamma0 * max(S1_H - 5, 0) + (1 + r) * cash
    X1_T = delta0 * S1_T + gamma0 * max(S1_T - 5, 0) + (1 + r) * cash
    assert X1_H == pytest.approx(-X1_T)
    assert not (X1_H > 1e-9 and X1_T >= -1e-9)
    assert not (X1_T > 1e-9 and X1_H >= -1e-9)

def test_example_1_2_4_lookback_option(base_model):
    """Exact values from Example 1.2.4 (Multi-period Lookback option)."""
    payoff = LookbackOption()
    result = PricingEngine().price(base_model, payoff, n_periods=3)

    assert result.value_grid["HHH"] == pytest.approx(0.0)
    assert result.value_grid["HHT"] == pytest.approx(8.0)
    assert result.value_grid["HTH"] == pytest.approx(0.0)
    assert result.value_grid["HTT"] == pytest.approx(6.0)
    assert result.value_grid["THH"] == pytest.approx(0.0)
    assert result.value_grid["THT"] == pytest.approx(2.0)
    assert result.value_grid["TTH"] == pytest.approx(2.0)
    assert result.value_grid["TTT"] == pytest.approx(3.50)

    assert result.value_grid["HH"] == pytest.approx(3.20)
    assert result.value_grid["HT"] == pytest.approx(2.40)
    assert result.value_grid["TH"] == pytest.approx(0.80)
    assert result.value_grid["TT"] == pytest.approx(2.20)

    assert result.value_grid["H"] == pytest.approx(2.24)
    assert result.value_grid["T"] == pytest.approx(1.20)

    assert result.v0 == pytest.approx(1.376)
    assert result.delta0 == pytest.approx(0.1733, abs=1e-3)

def test_example_1_3_1_put_state_reduction(base_model):
    """Exact values from Example 1.3.1 using state reduction v_n(s)."""
    payoff = EuropeanPut(strike=5.0)
    result = ReducedStateEngine().price(base_model, payoff, n_periods=3)

    assert result.value_grid[(3, 32.0)] == pytest.approx(0.0)
    assert result.value_grid[(3, 8.0)] == pytest.approx(0.0)
    assert result.value_grid[(3, 2.0)] == pytest.approx(3.0)
    assert result.value_grid[(3, 0.5)] == pytest.approx(4.50)

    assert result.value_grid[(0, 4.0)] == pytest.approx(0.864)

def test_example_1_3_2_lookback_state_reduction(base_model):
    """Exact values from Example 1.3.2 using state reduction v_n(s, m)."""
    payoff = LookbackOption()
    result = ReducedStateEngine().price(base_model, payoff, n_periods=3)

    assert result.value_grid[(3, 32.0, 32.0)] == pytest.approx(0.0)
    assert result.value_grid[(3, 8.0, 16.0)] == pytest.approx(8.0)
    assert result.value_grid[(3, 8.0, 8.0)] == pytest.approx(0.0)
    assert result.value_grid[(3, 2.0, 8.0)] == pytest.approx(6.0)
    assert result.value_grid[(3, 2.0, 4.0)] == pytest.approx(2.0)
    assert result.value_grid[(3, 0.5, 4.0)] == pytest.approx(3.50)
    assert result.value_grid[(0, 4.0, 4.0)] == pytest.approx(1.376)

def test_exercise_1_8_asian_option_state_reduction(base_model):
    """
    Exact values from Exercise 1.8 (Asian option).
    Validates that both the brute force engine and the state reduction engine
    converge to the same V0 of 1.216 using a running sum aggregate.
    """
    payoff = AsianOption(strike=4.0, n_periods=3)
    
    res_brute = PricingEngine().price(base_model, payoff, n_periods=3)
    res_reduced = ReducedStateEngine().price(base_model, payoff, n_periods=3)
    
    expected_v0 = 1.216
    
    assert res_brute.v0 == pytest.approx(expected_v0)
    assert res_reduced.v0 == pytest.approx(expected_v0)
    assert res_reduced.delta0 == pytest.approx(res_brute.delta0)

def test_exercise_2_2_expectations(base_model):
    """
    Exercise 2.2: Compute ES1, ES2, ES3 under risk-neutral (p=1/2) 
    and actual (p=2/3) probabilities.
    """
    rn_space = CoinTossSpace(n_periods=3, p=0.5)
    S1 = {w: base_model.price_path(w)[1] for w in rn_space.get_omega()}
    S2 = {w: base_model.price_path(w)[2] for w in rn_space.get_omega()}
    S3 = {w: base_model.price_path(w)[3] for w in rn_space.get_omega()}
    
    assert math.isclose(rn_space.expectation(S1), 4.0 * 1.25)
    assert math.isclose(rn_space.expectation(S2), 4.0 * (1.25**2))
    assert math.isclose(rn_space.expectation(S3), 4.0 * (1.25**3))
    
    act_space = CoinTossSpace(n_periods=3, p=2/3)
    assert math.isclose(act_space.expectation(S1), 4.0 * 1.5)
    assert math.isclose(act_space.expectation(S2), 4.0 * (1.5**2))
    assert math.isclose(act_space.expectation(S3), 4.0 * (1.5**3))

def test_exercise_2_4_random_walk_martingale():
    """Exercise 2.4: Symmetric random walk is a martingale."""
    space = CoinTossSpace(n_periods=3, p=0.5)
    
    process = []
    for n in range(4):
        if n == 0:
            process.append({"": 0.0})
            continue
            
        M_n = {}
        for seq in product("HT", repeat=n):
            path = "".join(seq)
            M_n[path] = sum(1.0 if coin == 'H' else -1.0 for coin in path)
        process.append(M_n)
        
    assert is_martingale(space, process)

def test_theorem_2_4_4_discounted_stock_is_martingale(base_model):
    """Theorem 2.4.4: Discounted stock price is a martingale under risk-neutral measure."""
    p_tilde, _ = base_model.risk_neutral_prob
    space = CoinTossSpace(n_periods=3, p=p_tilde)
    
    process = []
    for n in range(4):
        S_n = {}
        if n == 0:
            S_n[""] = base_model.s0
            process.append(S_n)
            continue
            
        for seq in product("HT", repeat=n):
            path = "".join(seq)
            prices = base_model.price_path(path)
            S_n[path] = prices[-1] / ((1 + base_model.r) ** n)
        process.append(S_n)
        
    assert is_martingale(space, process)

def test_example_2_5_4_running_maximum_is_not_markov(base_model):
    """
    Example 2.5.4: M_n = max S_k alone is NOT a Markov process.
    However, the two-dimensional state (S_n, M_n) IS Markov (per generalizations in 2.13).
    """
    space = CoinTossSpace(n_periods=3, p=2/3) 
    
    process_1d = []
    process_2d = []
    
    for n in range(4):
        M_n = {}
        M_n_2d = {}
        if n == 0:
            M_n[""] = base_model.s0
            M_n_2d[""] = (base_model.s0, base_model.s0)
            process_1d.append(M_n)
            process_2d.append(M_n_2d)
            continue
            
        for seq in product("HT", repeat=n):
            path = "".join(seq)
            prices = base_model.price_path(path)
            maximum = max(prices)
            M_n[path] = maximum
            M_n_2d[path] = (prices[-1], maximum)
            
        process_1d.append(M_n)
        process_2d.append(M_n_2d)
        
    assert not is_markov(space, process_1d)
    assert is_markov(space, process_2d)

def test_eq_2_3_2_and_2_3_5_risk_neutral_pricing_one_step(base_model):
    """
    Eq (2.3.2): (p_tilde*u + q_tilde*d) / (1+r) == 1
    Eq (2.3.5): S_n = 1/(1+r) * E_n[S_{n+1}] under risk-neutral measure.
    """
    p_tilde, q_tilde = base_model.risk_neutral_prob
    
    assert math.isclose((p_tilde * base_model.u + q_tilde * base_model.d) / (1 + base_model.r), 1.0)
    
    space = CoinTossSpace(n_periods=2, p=p_tilde)
    S_2 = {w: base_model.price_path(w)[-1] for w in space.get_omega()}
    
    E_1_S_2 = space.conditional_expectation(S_2, 1)
    
    for prefix in E_1_S_2:
        S_1 = base_model.price_path(prefix)[-1]
        assert math.isclose(S_1, (1 / (1 + base_model.r)) * E_1_S_2[prefix])

def test_theorem_2_4_5_discounted_wealth_is_martingale(base_model):
    """
    Theorem 2.4.5: Discounted wealth is a martingale under risk-neutral measure.
    Uses Eq. (2.4.6) and verifies Eq. (2.4.7).
    """
    N = 3
    call = EuropeanCall(strike=5.0)
    engine = PricingEngine()
    result = engine.price(base_model, call, n_periods=N)

    p_tilde, _ = base_model.risk_neutral_prob
    space = CoinTossSpace(n_periods=N, p=p_tilde)

    X = []
    for n in range(N + 1):
        X_n = {}
        if n == 0:
            X_n[""] = result.v0  
            X.append(X_n)
            continue

        for seq in product("HT", repeat=n):
            path = "".join(seq)
            prev_path = path[:-1]
            
            delta_n = result.delta_grid[prev_path]
            X_prev = X[n-1][prev_path]
            
            S_prev = base_model.price_path(prev_path)[-1] if prev_path else base_model.s0
            S_curr = base_model.price_path(path)[-1]

            X_n[path] = delta_n * S_curr + (1 + base_model.r) * (X_prev - delta_n * S_prev)
        X.append(X_n)

    discounted_X = []
    for n in range(N + 1):
        discounted_X.append({p: v / ((1 + base_model.r)**n) for p, v in X[n].items()})

    assert is_martingale(space, discounted_X)

def test_exercise_2_3_convex_function_of_martingale_is_submartingale():
    """
    Exercise 2.3: A convex function (phi(x) = x^2) applied to a martingale 
    results in a submartingale.
    """
    space = CoinTossSpace(n_periods=3, p=0.5)
    
    M = []
    for n in range(4):
        if n == 0:
            M.append({"": 0.0})
        else:
            M.append({ "".join(seq): sum(1.0 if c == 'H' else -1.0 for c in seq)
                       for seq in product("HT", repeat=n) })

    phi_M = []
    for n in range(4):
        phi_M.append({path: val**2 for path, val in M[n].items()})

    assert is_submartingale(space, phi_M)
    assert not is_martingale(space, phi_M)  

def test_exercise_2_4_geometric_symmetric_random_walk():
    """
    Exercise 2.4(ii): Verifies that the normalized geometric symmetric 
    random walk is a martingale.
    """
    space = CoinTossSpace(n_periods=3, p=0.5)
    sigma = 0.5
    normalization = 2.0 / (math.exp(sigma) + math.exp(-sigma))

    process = []
    for n in range(4):
        if n == 0:
            process.append({"": 1.0})
        else:
            S_n = {}
            for seq in product("HT", repeat=n):
                path = "".join(seq)
                M_n = sum(1.0 if c == 'H' else -1.0 for c in path)
                S_n[path] = math.exp(sigma * M_n) * (normalization ** n)
            process.append(S_n)

    assert is_martingale(space, process)

def test_exercise_2_8_risk_neutral_pricing_formula(base_model):
    """
    Exercise 2.8: Demonstrates that recursive algorithm pricing V_n (1.2.16) 
    exactly matches the risk-neutral conditional expectation Eq. (2.4.11).
    """
    N = 3
    payoff = LookbackOption()
    result = PricingEngine().price(base_model, payoff, n_periods=N)

    p_tilde, _ = base_model.risk_neutral_prob
    space = CoinTossSpace(n_periods=N, p=p_tilde)

    V_N = {path: result.value_grid[path] for path in space.get_omega()}

    for n in range(N):
        expected_V_N = space.conditional_expectation(V_N, n)
        discount_factor = (1 + base_model.r) ** (N - n)

        prefixes = [""] if n == 0 else ["".join(seq) for seq in product("HT", repeat=n)]
        for prefix in prefixes:
            v_n_martingale = expected_V_N[prefix] / discount_factor
            v_n_algorithmic = result.value_grid[prefix]
            assert math.isclose(v_n_martingale, v_n_algorithmic, abs_tol=1e-9)


def test_exercise_2_11_put_call_parity(base_model):
    """
    Exercise 2.11: Put-Call Parity properties for European Options and Forwards.
    Confirms C_n = F_n + P_n, and verifies static Forward pricing F_0.
    """
    N = 3
    K = 5.0
    
    engine = PricingEngine()
    res_c = engine.price(base_model, EuropeanCall(strike=K), n_periods=N)
    res_p = engine.price(base_model, EuropeanPut(strike=K), n_periods=N)
    res_f = engine.price(base_model, Forward(delivery_price=K), n_periods=N)

    for n in range(N + 1):
        prefixes = [""] if n == 0 else ["".join(seq) for seq in product("HT", repeat=n)]
        for p in prefixes:
            c_n = res_c.value_grid[p]
            expected_c_n = res_f.value_grid[p] + res_p.value_grid[p]
            assert math.isclose(c_n, expected_c_n, abs_tol=1e-9)

    expected_f0 = base_model.s0 - K / ((1 + base_model.r)**N)
    assert math.isclose(res_f.v0, expected_f0, abs_tol=1e-9)


def test_exercise_2_12_chooser_option(base_model):
    """
    Exercise 2.12: Evaluates a Chooser option at time m.
    Shows the time 0 price is Put(K, N) + Call(K / (1+r)^{N-m}, m)
    relying solely on martingale properties and engine combinations.
    """
    N = 3
    m = 1
    K = 5.0

    engine = PricingEngine()
    res_call_N = engine.price(base_model, EuropeanCall(strike=K), n_periods=N)
    res_put_N = engine.price(base_model, EuropeanPut(strike=K), n_periods=N)

    chooser_m = {}
    for seq in product("HT", repeat=m):
        path = "".join(seq)
        chooser_m[path] = max(res_call_N.value_grid[path], res_put_N.value_grid[path])

    p_tilde, _ = base_model.risk_neutral_prob
    space = CoinTossSpace(n_periods=m, p=p_tilde)
    chooser_0 = space.expectation(chooser_m) / ((1 + base_model.r)**m)

    adjusted_strike = K / ((1 + base_model.r)**(N - m))
    price_put_N = res_put_N.v0
    price_call_m = engine.price(base_model, EuropeanCall(strike=adjusted_strike), n_periods=m).v0

    assert math.isclose(chooser_0, price_put_N + price_call_m, abs_tol=1e-9)

def test_exercise_2_7_martingale_not_markov():
    """
    Exercise 2.7: A stochastic process that is a martingale but not Markov.
    Constructs a custom M_n where reaching the exact same state (M_2 = 0) 
    via two different paths (HH vs TH) leads to two strictly different 
    future probability distributions for M_3, destroying the Markov property.
    """
    space = CoinTossSpace(n_periods=3, p=0.5)
    process = [
        {"": 0.0},
        {"H": 1.0, "T": -1.0},
        {"HH": 0.0, "HT": 2.0, "TH": 0.0, "TT": -2.0},
        {
            "HHH": 1.0, "HHT": -1.0,
            "HTH": 2.0, "HTT": 2.0,
            "THH": 5.0, "THT": -5.0,
            "TTH": -2.0, "TTT": -2.0
        }
    ]
    
    assert is_martingale(space, process)
    assert not is_markov(space, process)

def test_exercise_2_13_asian_option_markov(base_model):
    """
    Exercise 2.13 (i): The two-dimensional process (S_n, Y_n) where Y_n = sum_{k=0}^n S_k
    is a valid K-dimensional Markov process.
    """
    N = 3
    p_tilde, _ = base_model.risk_neutral_prob
    space = CoinTossSpace(n_periods=N, p=p_tilde)
    
    process = []
    for n in range(N + 1):
        state_n = {}
        prefixes = [""] if n == 0 else ["".join(seq) for seq in product("HT", repeat=n)]
        for p in prefixes:
            prices = base_model.price_path(p)
            y_n = sum(prices)
            s_n = prices[-1]
            state_n[p] = (s_n, y_n)
        process.append(state_n)
        
    assert is_markov(space, process)

def test_exercise_2_14_delayed_asian_option_markov_and_pricing(base_model):
    """
    Exercise 2.14: Delayed Asian option pricing where Y_n sums S_k from M+1 to N.
    (i) Verifies the (S_n, Y_n) process is Markov under the risk-neutral measure.
    (ii) Validates state reduction engine against brute-force engine.
    """
    N = 3
    M = 1
    K = 4.0
    
    p_tilde, _ = base_model.risk_neutral_prob
    space = CoinTossSpace(n_periods=N, p=p_tilde)
    
    process = []
    for n in range(N + 1):
        state_n = {}
        prefixes = [""] if n == 0 else ["".join(seq) for seq in product("HT", repeat=n)]
        for p in prefixes:
            prices = base_model.price_path(p)
            if n <= M:
                y_n = 0.0
            else:
                y_n = sum(prices[M+1:n+1])
            s_n = prices[-1]
            state_n[p] = (s_n, y_n)
        process.append(state_n)
        
    assert is_markov(space, process)
    
    payoff = DelayedAsianOption(strike=K, n_periods=N, m_delay=M)
    res_brute = PricingEngine().price(base_model, payoff, n_periods=N)
    res_reduced = ReducedStateEngine().price(base_model, payoff, n_periods=N)
    
    assert res_reduced.v0 == pytest.approx(res_brute.v0)
    assert res_reduced.delta0 == pytest.approx(res_brute.delta0)

def test_exercise_2_14_delayed_asian_option_without_delay(base_model):
    """
    Exercise 2.14 with M=0 (the book allows 0 <= M <= N-1): Y_N = S_1 + ... + S_N, so S_0
    is not averaged. By hand, with N=3 and K=4, the positive payoffs (Y_3/3 - 4)^+ are
    44/3 (HHH), 20/3 (HHT), 8/3 (HTH), 2/3 (HTT) and 2/3 (THH), so
    V0 = (4/5)^3 * (1/8) * 76/3 = 608/375. Both engines must reproduce it.
    """
    payoff = DelayedAsianOption(strike=4.0, n_periods=3, m_delay=0)
    res_brute = PricingEngine().price(base_model, payoff, n_periods=3)
    res_reduced = ReducedStateEngine().price(base_model, payoff, n_periods=3)

    assert res_brute.v0 == pytest.approx(608.0 / 375.0)
    assert res_reduced.v0 == pytest.approx(608.0 / 375.0)
    assert res_reduced.delta0 == pytest.approx(res_brute.delta0)

def test_example_3_1_2_lookback_option(base_model):
    """
    Example 3.1.2: Pricing a three-period lookback option via Change of Measure.
    Uses the model from Example 1.2.4 with actual probability p=2/3.
    """
    n_periods = 3
    actual_space = CoinTossSpace(n_periods=n_periods, p=2/3)
    rn_space = CoinTossSpace(n_periods=n_periods, p=0.5)

    z_dict = radon_nikodym_derivative(actual_space, rn_space)
    
    assert z_dict["HHH"] == pytest.approx(27/64)
    assert z_dict["HHT"] == pytest.approx(27/32)
    assert z_dict["HTH"] == pytest.approx(27/32)
    assert z_dict["HTT"] == pytest.approx(27/16)
    assert z_dict["THH"] == pytest.approx(27/32)
    assert z_dict["THT"] == pytest.approx(27/16)
    assert z_dict["TTH"] == pytest.approx(27/16)
    assert z_dict["TTT"] == pytest.approx(27/8)

    payoff = LookbackOption()
    payoff_dict = {
        w: payoff.compute(base_model.price_path(w))
        for w in actual_space.get_omega()
    }

    assert payoff_dict["HHH"] == pytest.approx(0.0)
    assert payoff_dict["HHT"] == pytest.approx(8.0)
    assert payoff_dict["HTT"] == pytest.approx(6.0)
    assert payoff_dict["TTT"] == pytest.approx(3.5)

    v0_rn = sum(
        payoff_dict[w] * rn_space.probability(w)
        for w in rn_space.get_omega()
    ) / ((1 + base_model.r) ** n_periods)
    assert v0_rn == pytest.approx(1.376)

    zeta_dict = state_price_density(actual_space, rn_space, base_model.r, n_periods)
    v0_state_prices = price_via_state_prices(payoff_dict, actual_space, zeta_dict)
    assert v0_state_prices == pytest.approx(1.376)

def test_exercise_3_4_asian_option(base_model):
    """
    Exercise 3.4 (i)-(ii): Explicitly compute state price densities and 
    use them to price the Asian option of Exercise 1.8.
    """
    n_periods = 3
    actual_space = CoinTossSpace(n_periods=n_periods, p=2/3)
    rn_space = CoinTossSpace(n_periods=n_periods, p=0.5)

    zeta_dict = state_price_density(actual_space, rn_space, base_model.r, n_periods)

    assert zeta_dict["HHH"] == pytest.approx(0.216)  
    
    assert zeta_dict["HHT"] == pytest.approx(0.432)  
    assert zeta_dict["HTH"] == pytest.approx(0.432)
    assert zeta_dict["THH"] == pytest.approx(0.432)
    
    assert zeta_dict["HTT"] == pytest.approx(0.864)  
    assert zeta_dict["THT"] == pytest.approx(0.864)
    assert zeta_dict["TTH"] == pytest.approx(0.864)
    
    assert zeta_dict["TTT"] == pytest.approx(1.728)  

    payoff = AsianOption(strike=4.0, n_periods=n_periods)
    payoff_dict = {
        w: payoff.compute(base_model.price_path(w))
        for w in actual_space.get_omega()
    }
    
    v0_asian = price_via_state_prices(payoff_dict, actual_space, zeta_dict)
    assert v0_asian == pytest.approx(1.216)

def test_example_3_2_3_radon_nikodym_process(base_model):
    """
    Example 3.2.3: Recomputes the Z_n process for the three-period model 
    of Example 3.1.2 with actual probability p=2/3.
    """
    n_periods = 3
    actual_space = CoinTossSpace(n_periods=n_periods, p=2/3)
    rn_space = CoinTossSpace(n_periods=n_periods, p=0.5)

    z_process = radon_nikodym_process(actual_space, rn_space)

    assert z_process[2]["HH"] == pytest.approx(9/16)
    assert z_process[2]["HT"] == pytest.approx(9/8)
    assert z_process[2]["TH"] == pytest.approx(9/8)
    assert z_process[2]["TT"] == pytest.approx(9/4)

    assert z_process[1]["H"] == pytest.approx(3/4)
    assert z_process[1]["T"] == pytest.approx(3/2)

    assert z_process[0][""] == pytest.approx(1.0)


def test_exercise_3_4_iii_iv_asian_option_state_prices(base_model):
    """
    Exercise 3.4 (iii)-(iv): Compute state price densities zeta_2 and use 
    the state-price pricing formula at n=2 to recover V_2(HT) and V_2(TH) for 
    the Exercise 1.8 Asian option.
    """
    n_periods = 3
    actual_space = CoinTossSpace(n_periods=n_periods, p=2/3)
    rn_space = CoinTossSpace(n_periods=n_periods, p=0.5)

    zeta_process = state_price_density_process(actual_space, rn_space, base_model.r)
    assert zeta_process[2]["HT"] == pytest.approx(zeta_process[2]["TH"])

    payoff = AsianOption(strike=4.0, n_periods=n_periods)
    payoff_dict = {
        w: payoff.compute(base_model.price_path(w))
        for w in actual_space.get_omega()
    }
    
    v_2 = price_step_via_state_density_process(payoff_dict, actual_space, zeta_process, 2)
    
    assert v_2["HT"] != pytest.approx(v_2["TH"])

    engine = ReducedStateEngine()
    res_reduced = engine.price(base_model, payoff, n_periods=n_periods)
    
    v_2_ht_reduced = res_reduced.value_grid[(2, 4.0, 16.0)]
    assert v_2["HT"] == pytest.approx(v_2_ht_reduced)
    
    v_2_th_reduced = res_reduced.value_grid[(2, 4.0, 10.0)]
    assert v_2["TH"] == pytest.approx(v_2_th_reduced)


def test_exercise_3_3_discounted_stock_martingale(base_model):
    """
    Exercise 3.3: Build M_n = E_n[S_3] for the model of Figure 3.1.1 with 
    the actual probabilities (p=2/3), and assert it is a martingale.
    """
    n_periods = 3
    actual_space = CoinTossSpace(n_periods=n_periods, p=2/3)
    
    s_3_dict = {w: base_model.price_path(w)[-1] for w in actual_space.get_omega()}
    
    m_process = [actual_space.conditional_expectation(s_3_dict, n) for n in range(n_periods + 1)]
    
    assert is_martingale(actual_space, m_process)


def test_example_3_3_2_log_utility():
    """
    Example 3.3.2: Two-period optimal investment under log utility.
    Cross-validates the general solver against hand-verified numeric values.
    """
    model = BinomialStockModel(s0=4.0, u=2.0, d=0.5, r=0.25)
    actual_space = CoinTossSpace(n_periods=2, p=2/3)
    utility = LogUtility()

    x_n_dict, result = solve_optimal_investment(model, actual_space, utility, x0=4.0)

    assert x_n_dict["HH"] == pytest.approx(100.0 / 9.0)
    assert x_n_dict["HT"] == pytest.approx(50.0 / 9.0)
    assert x_n_dict["TH"] == pytest.approx(50.0 / 9.0)
    assert x_n_dict["TT"] == pytest.approx(25.0 / 9.0)

    assert result.delta_grid[(0, 4.0)] == pytest.approx(5.0 / 9.0)
    assert result.delta_grid[(1, 8.0)] == pytest.approx(25.0 / 54.0)
    assert result.delta_grid[(1, 2.0)] == pytest.approx(25.0 / 27.0)

    assert result.value_grid[(1, 8.0)] == pytest.approx(20.0 / 3.0)
    assert result.value_grid[(1, 2.0)] == pytest.approx(10.0 / 3.0)


def test_exercise_3_6_log_utility_process():
    """
    Exercise 3.6: Verify X_n = X_0 / zeta_n at every step n for LogUtility.
    """
    model = BinomialStockModel(s0=4.0, u=2.0, d=0.5, r=0.25)
    actual_space = CoinTossSpace(n_periods=3, p=0.6)
    rn_space = CoinTossSpace(n_periods=3, p=0.5)

    utility = LogUtility()
    x0 = 5.0
    x_n_dict, result = solve_optimal_investment(model, actual_space, utility, x0=x0)

    zeta_process = state_price_density_process(actual_space, rn_space, model.r)

    for w in actual_space.get_omega():
        for n in range(4):
            prefix = w[:n]
            s_n = model.price_path(prefix)[-1]
            expected_x_n = x0 / zeta_process[n][prefix]
            assert result.value_grid[(n, s_n)] == pytest.approx(expected_x_n)


def test_exercise_3_7_power_utility_closed_form():
    """
    Exercise 3.7: Validate PowerUtility closed-form matches the 
    general Lagrangian approach (Eq. 3.3.26 via brentq numeric solver).
    """
    model = BinomialStockModel(s0=4.0, u=2.0, d=0.5, r=0.25)
    actual_space = CoinTossSpace(n_periods=3, p=0.6)

    utility_exact = PowerUtility(p=-1.0)
    x_n_exact, _ = solve_optimal_investment(model, actual_space, utility_exact, x0=10.0)

    class GenericPowerUtility(PowerUtility):
        def get_closed_form_lambda(self, x0, actual_space, z_dict, r):
            return None
            
    utility_numeric = GenericPowerUtility(p=-1.0)
    x_n_numeric, _ = solve_optimal_investment(model, actual_space, utility_numeric, x0=10.0)

    for w in actual_space.get_omega():
        assert x_n_exact[w] == pytest.approx(x_n_numeric[w])


def test_exercise_3_9_goal_probability():
    """
    Exercise 3.9: Maximizing probability of reaching goal.
    Assert X_N*(w) = gamma for the cheapest paths.
    """
    actual_space = CoinTossSpace(n_periods=2, p=2/3)
    rn_space = CoinTossSpace(n_periods=2, p=0.5)

    x_n_dict = solve_goal_probability_maximization(
        actual_space, rn_space, r=0.25, x0=3.2, gamma=10.0
    )

    values = list(x_n_dict.values())
    assert values.count(10.0) == 2
    assert values.count(0.0) == 2

def test_example_4_2_1_american_put():
    """
    Example 4.2.1: Two-period American put, strike 5, S0=4, u=2, d=0.5, r=0.25.
    v2(16)=0, v2(4)=1, v2(1)=4.
    v1(8)=0.40, v1(2)=3 (early exercise here).
    v0(4)=1.36, delta0 ~ -0.4333.
    Consumption at (1, 2) is 1.0.
    """
    model = BinomialStockModel(s0=4.0, u=2.0, d=0.5, r=0.25)
    payoff = EuropeanPut(strike=5.0)  
    
    engine = AmericanEngine()
    res = engine.price(model, payoff, n_periods=2)
    
    assert res.value_grid[(2, 16.0)] == pytest.approx(0.0)
    assert res.value_grid[(2, 4.0)] == pytest.approx(1.0)
    assert res.value_grid[(2, 1.0)] == pytest.approx(4.0)
    
    assert res.value_grid[(1, 8.0)] == pytest.approx(0.40)
    assert res.value_grid[(1, 2.0)] == pytest.approx(3.0)
    
    assert res.value_grid[(0, 4.0)] == pytest.approx(1.36)
    assert res.delta0 == pytest.approx(-13.0 / 30.0, rel=1e-3)
    
    assert res.consumption_grid[(1, 2.0)] == pytest.approx(1.0)


def test_exercise_4_1_put_call_straddle():
    """
    Exercise 4.1: Compare American Straddle with sum of American Call + Put.
    S0=4, u=2, d=0.5, r=0.25, N=3.
    V0^S < V0^P + V0^C
    """
    model = BinomialStockModel(s0=4.0, u=2.0, d=0.5, r=0.25)
    
    class StraddlePayoff(Payoff):
        def __init__(self, strike: float):
            self.strike = strike
        def compute(self, path: np.ndarray) -> float:
            return max(self.strike - path[-1], 0.0) + max(path[-1] - self.strike, 0.0)
    
    engine = AmericanEngine()
    
    v0_put = engine.price(model, EuropeanPut(strike=4.0), n_periods=3).v0
    v0_call = engine.price(model, EuropeanCall(strike=4.0), n_periods=3).v0
    v0_straddle = engine.price(model, StraddlePayoff(strike=4.0), n_periods=3).v0
    
    assert v0_straddle < v0_put + v0_call

def test_example_4_2_1_stopped_processes(base_model):
    """
    Example 4.2.1 continued (p. 97-100).
    Evaluates stopping the discounted stock price M_n and the discounted 
    American put price Y_n at stopping time tau and non-stopping time rho.
    """
    p_tilde, _ = base_model.risk_neutral_prob
    space = CoinTossSpace(n_periods=2, p=p_tilde)
    
    tau = {"HH": float('inf'), "HT": 2.0, "TH": 1.0, "TT": 1.0}
    rho = {"HH": 0.0, "HT": 0.0, "TH": 1.0, "TT": 2.0}
    
    assert is_stopping_time(space, tau)
    assert not is_stopping_time(space, rho)
    
    M = []
    for n in range(3):
        level = {}
        prefixes = [""] if n == 0 else ["".join(seq) for seq in product("HT", repeat=n)]
        for p in prefixes:
            s_n = base_model.price_path(p)[-1]
            level[p] = ((4.0/5.0) ** n) * s_n
        M.append(level)
        
    assert is_martingale(space, M)
    
    M_tau = stop_process(M, tau)
    assert M_tau[1]["H"] == pytest.approx(6.40)
    assert M_tau[2]["TH"] == pytest.approx(1.60)
    assert M_tau[2]["TT"] == pytest.approx(1.60)
    assert is_martingale(space, M_tau)
    
    M_rho = stop_process(M, rho)
    assert not is_martingale(space, M_rho)
    
    engine = AmericanEngine()
    res = engine.price(base_model, EuropeanPut(strike=5.0), n_periods=2)
    
    Y = []
    for n in range(3):
        level = {}
        prefixes = [""] if n == 0 else ["".join(seq) for seq in product("HT", repeat=n)]
        for p in prefixes:
            s_n = base_model.price_path(p)[-1]
            v = res.value_grid[(n, s_n)]
            level[p] = ((4.0/5.0) ** n) * v
        Y.append(level)
        
    assert is_supermartingale(space, Y)
    assert not is_martingale(space, Y)
    
    Y_tau = stop_process(Y, tau)
    assert Y_tau[2]["HH"] == pytest.approx(0.0)
    assert Y_tau[2]["HT"] == pytest.approx(0.64)
    assert Y_tau[2]["TH"] == pytest.approx(2.40)
    assert Y_tau[2]["TT"] == pytest.approx(2.40)
    assert is_martingale(space, Y_tau)

def test_exercise_4_4_insider_payoff():
    """
    Exercise 4.4: Insider payoff under rho has a higher risk-neutral expectation (1.74)
    than the standard American put price (1.36).
    """
    space = CoinTossSpace(n_periods=2, p=0.5)
    
    rho = {"HH": 0.0, "HT": 0.0, "TH": 1.0, "TT": 2.0}
    Y_payoff = {"HH": 1.0, "HT": 1.0, "TH": 3.0, "TT": 4.0}
    
    expected_val = 0.0
    for w in space.get_omega():
        prob = space.probability(w)
        discount = (4.0/5.0) ** rho[w]
        expected_val += prob * discount * Y_payoff[w]
        
    assert expected_val == pytest.approx(1.74)
    assert expected_val > 1.36

def test_example_4_2_1_continued_via_definition(base_model):
    """
    Example 4.2.1 continued. Evaluates Eq. (4.4.3), (4.4.4), and (4.4.5) explicitly 
    by listing the limited set of available stopping times in each sub-branch 
    to confirm the definitional maximum matches the recursive algorithm.
    """
    discount = 1.0 / (1.0 + base_model.r)
    
    v1_h = max(0.0, discount * 0.5, discount * 0.5)
    assert v1_h == pytest.approx(0.40)
    
    v1_t = max(3.0, 2.0)
    assert v1_t == pytest.approx(3.0)
    
    v0 = max(1.0, discount * (0.5 * v1_h + 0.5 * v1_t))
    assert v0 == pytest.approx(1.36)

def test_exercise_4_5_stopping_time_enumeration(base_model):
    """
    Exercise 4.5: Exhaustive enumeration of all 26 stopping times in S_0 
    for the two-period model. The maximal expected discounted payoff must 
    yield 1.36 and correspond exactly to the optimal stopping time in (4.4.6).
    """
    p_tilde, _ = base_model.risk_neutral_prob
    space = CoinTossSpace(n_periods=2, p=p_tilde)
    omega = space.get_omega()
    
    possible_times = [0, 1, 2, float('inf')]
    
    valid_taus = []
    for combo in product(possible_times, repeat=4):
        tau = dict(zip(omega, combo))
        if is_stopping_time(space, tau):
            valid_taus.append(tau)
            
    assert len(valid_taus) == 26
    
    max_expected_val = -1.0
    optimal_taus = []  
    
    for tau in valid_taus:
        expected_val = 0.0
        for w in omega:
            t = tau[w]
            if t <= 2:
                s_t = base_model.price_path(w[:int(t)])[-1]
                g_t = max(5.0 - s_t, 0.0)
                expected_val += space.probability(w) * ((1 / (1 + base_model.r))**t) * g_t
                
        if expected_val > max_expected_val + 1e-9:
            max_expected_val = expected_val
            optimal_taus = [tau]
        elif math.isclose(expected_val, max_expected_val, rel_tol=1e-9, abs_tol=1e-9):
            optimal_taus.append(tau)
            
    assert max_expected_val == pytest.approx(1.36)
    
    book_tau = {"HH": float('inf'), "HT": 2.0, "TH": 1.0, "TT": 1.0}
    assert book_tau in optimal_taus

def test_exercise_4_3_running_average_put(base_model):
    """
    Exercise 4.3: American put on the running average.
    Cross-validates AmericanEngine's path-dependent framework against a 
    pure brute-force DP algorithm applied explicitly over the tree of histories.
    """
    K = 4.0
    N = 3
    payoff = RunningAveragePut(strike=K)
    
    engine_v0 = AmericanEngine().price(base_model, payoff, n_periods=N).v0
    
    space = CoinTossSpace(n_periods=N, p=0.5)
    V = {}
    
    for w in space.get_omega():
        path = base_model.price_path(w)
        V[w] = max(K - sum(path) / (N + 1), 0.0)
        
    for n in range(N - 1, -1, -1):
        prefixes = [""] if n == 0 else ["".join(seq) for seq in product("HT", repeat=n)]
        V_new = {}
        for p in prefixes:
            cont = (1 / (1 + base_model.r)) * (0.5 * V[p+"H"] + 0.5 * V[p+"T"])
            path = base_model.price_path(p)
            intr = max(K - sum(path) / (n + 1), 0.0)
            V_new[p] = max(intr, cont)
        V = V_new
        
    brute_v0 = V[""]
    
    assert engine_v0 == pytest.approx(brute_v0)

def test_exercise_4_6_and_4_7_bounds(base_model):
    """
    Exercise 4.6 (ii) and (iii): Bounds on the American put.
    Validates V_0^{AP} <= V_0^{EC} + K - S_0 (4.8.4) and 
    V_0^{EC} - S_0 + K/(1+r)^N <= V_0^{AP} (4.8.5).
    """
    N = 3
    K = 5.0
    
    v0_ap = AmericanEngine().price(base_model, EuropeanPut(strike=K), n_periods=N).v0
    v0_ec = ReducedStateEngine().price(base_model, EuropeanCall(strike=K), n_periods=N).v0
    
    assert v0_ap <= v0_ec + K - base_model.s0 + 1e-9
    
    lower_bound = v0_ec - base_model.s0 + K / ((1 + base_model.r) ** N)
    assert v0_ap >= lower_bound - 1e-9

def test_example_4_2_1_put_premium_vs_call(base_model):
    """
    Contrast motivating Theorem 4.5.1: In the model of Example 4.2.1 
    (S_0=4, u=2, d=0.5, r=0.25), an American put has a strict early exercise 
    premium, while an American call does not.
    """
    K = 5.0
    n_periods = 2
    
    put_payoff = EuropeanPut(strike=K)
    call_payoff = EuropeanCall(strike=K)
    
    am_engine = AmericanEngine()
    eu_engine = ReducedStateEngine()
    
    am_put_res = am_engine.price(base_model, put_payoff, n_periods)
    eu_put_res = eu_engine.price(base_model, put_payoff, n_periods)
    
    assert am_put_res.v0 == pytest.approx(1.36)
    assert am_put_res.v0 > eu_put_res.v0 + 1e-9
    
    assert any(c > 1e-9 for c in am_put_res.consumption_grid.values())
    
    am_call_res = am_engine.price(base_model, call_payoff, n_periods)
    eu_call_res = eu_engine.price(base_model, call_payoff, n_periods)
    
    assert am_call_res.v0 == pytest.approx(eu_call_res.v0)
    
    for c in am_call_res.consumption_grid.values():
        assert c == pytest.approx(0.0)

def test_page_126_explicit_tau_1_probabilities():
    """
    Explicit probabilities on page 126 for reaching level 1:
    P{tau_1 = 1} = 1/2
    P{tau_1 = 3} = 1/8
    P{tau_1 = 5} = 1/16
    
    Verified via closed-form formula (Route 1) AND brute-force counting over Omega (Route 2).
    """
    p_1 = first_passage_time_distribution(j=1, p=0.5)  # tau_1 = 1 => 2j-1 = 1 => j = 1
    p_3 = first_passage_time_distribution(j=2, p=0.5)  # tau_1 = 3 => 2j-1 = 3 => j = 2
    p_5 = first_passage_time_distribution(j=3, p=0.5)  # tau_1 = 5 => 2j-1 = 5 => j = 3
    
    assert p_1 == pytest.approx(1/2)
    assert p_3 == pytest.approx(1/8)
    assert p_5 == pytest.approx(1/16)
    
    space = CoinTossSpace(n_periods=5, p=0.5)
    count_1, count_3, count_5 = 0, 0, 0
    
    for w in space.get_omega():
        path = symmetric_random_walk_path(w)
        tau = first_passage_time(path, 1)
        if tau == 1:
            count_1 += 1
        elif tau == 3:
            count_3 += 1
        elif tau == 5:
            count_5 += 1
            
    prob_1 = count_1 / 32.0
    prob_3 = count_3 / 32.0
    prob_5 = count_5 / 32.0
    
    assert prob_1 == pytest.approx(1/2)
    assert prob_3 == pytest.approx(1/8)
    assert prob_5 == pytest.approx(1/16)

def test_exercise_5_1_multiplicative_property_mgf_for_american_put():
    """
    Exercise 5.1 / Eq. (5.7.1) evaluated at exact values m=2 and alpha=4/5.
    This serves as a preview to Section 5.4 (Perpetual American Put), where alpha = 1 / (1+r).
    
    Double-verifies the algorithmic evaluation against a manual paper-computed fraction.
    """
    m = 2
    alpha = 4.0 / 5.0
    
    val_m2 = first_passage_time_mgf(alpha, m)
    
    val_m1_squared = first_passage_time_mgf(alpha, 1) ** 2
    
    assert math.isclose(val_m2, val_m1_squared, abs_tol=1e-9)
    assert val_m2 == pytest.approx(1.0 / 4.0)

def test_exercise_5_4_ii_tau_2_distribution_via_reflection():
    """
    Exercise 5.4(ii): Determine P{tau_2 = 2k} using the reflection principle.
    By Ex 5.1, tau_2 has the same distribution as the sum of two independent tau_1.
    So P{tau_2 = 2k} = sum_{j=1}^k P{tau_1 = 2j-1} * P{tau_1 = 2(k - j + 1) - 1}.
    We compare this convolution to the exact power series coefficients from Ex 5.4(i).
    """
    for k in [1, 2, 3, 4]:
        # Route 1: Convolution of tau_1 computed strictly via path reflection formulas
        prob_conv = 0.0
        for j in range(1, k + 1):
            p1 = first_passage_time_distribution_via_reflection(j)
            p2 = first_passage_time_distribution_via_reflection(k - j + 1)
            prob_conv += p1 * p2
            
        # Route 2: Power series coefficient expansion evaluated natively
        # P{tau_2 = 2k} = (1/2)^{2k} * (2k)! / ((k+1)! k!)
        prob_series = (0.5 ** (2 * k)) * math.factorial(2 * k) / (math.factorial(k + 1) * math.factorial(k))
        
        assert math.isclose(prob_conv, prob_series, abs_tol=1e-9)

def test_figure_5_3_1_path_reflection_bijection():
    """
    Figure 5.3.1 / p. 128: Combinatorial path-counting for j=2 (3 tosses).
    Out of 8 paths total, exactly 5 reach level 1.
    The path HTT reaches 1 at step 1 and ends at -1. Its reflected path 
    from that point onward is HHH, which ends at 3.
    """
    space = CoinTossSpace(n_periods=3, p=0.5)
    paths_reaching_1 = []
    
    for w in space.get_omega():
        path = symmetric_random_walk_path(w)
        tau = first_passage_time(path, 1)
        if tau <= 3:
            paths_reaching_1.append((w, tau))
            
    assert len(paths_reaching_1) == 5
    
    w_target = "HTT"
    tau_target = first_passage_time(symmetric_random_walk_path(w_target), 1)
    
    assert tau_target == 1
    
    reflected_w = w_target[:tau_target]
    for coin in w_target[tau_target:]:
        reflected_w += 'H' if coin == 'T' else 'T'
        
    assert reflected_w == "HHH"
    
    path_reflected = symmetric_random_walk_path(reflected_w)
    assert path_reflected[-1] == 3.0

def test_figure_5_4_1_perpetual_put_values():
    """
    Figure 5.4.1 (Eqs. 5.4.4 - 5.4.6): Evaluates the perpetual put 
    at the exact discrete nodes provided by the book for K=4.
    """
    assert perpetual_put_value(8.0, 4.0) == pytest.approx(0.5)
    assert perpetual_put_value(4.0, 4.0) == pytest.approx(1.0)
    assert perpetual_put_value(2.0, 4.0) == pytest.approx(2.0)
    assert perpetual_put_value(1.0, 4.0) == pytest.approx(3.0)
    assert perpetual_put_value(0.5, 4.0) == pytest.approx(3.5)

def test_page_130_exercise_policy_values():
    """
    Page 130: Exact expected discounted payoffs for deterministic
    level-hitting policies tau_{-m} with K=4.
    """
    assert exercise_policy_value(m=1, K=4.0) == pytest.approx(1.0)
    assert exercise_policy_value(m=2, K=4.0) == pytest.approx(0.75)
    assert exercise_policy_value(m=3, K=4.0) == pytest.approx(7.0 / 16.0)

def test_exercise_5_6_finite_put_approaching_perpetual():
    """
    Exercise 5.6: Double route verification. The finite expiration American put
    computed algorithmically by AmericanEngine must perfectly match the specific 
    printed numerical constants 0.80, 0.928, and 0.96896 for N=1, 3, 5.
    """
    model = BinomialStockModel(s0=4.0, u=2.0, d=0.5, r=0.25)
    payoff = EuropeanPut(strike=4.0)
    engine = AmericanEngine()
    
    assert engine.price(model, payoff, n_periods=1).v0 == pytest.approx(0.80, abs=1e-5)
    assert engine.price(model, payoff, n_periods=3).v0 == pytest.approx(0.928, abs=1e-5)
    assert engine.price(model, payoff, n_periods=5).v0 == pytest.approx(0.96896, abs=1e-5)

def test_exercise_5_8_ii_perpetual_call_limit():
    """
    Exercise 5.8(ii): Shows that exercising the perpetual call at any fixed time n 
    gives an expected discounted payoff of S_0 - K/(1+r)^n, which strictly approaches 
    S_0 (the perpetual value) as n -> infinity.
    """
    s0 = 4.0
    k = 4.0
    r = 0.25
    
    exact_perpetual = perpetual_call_value(s0)
    
    val_10 = s0 - k / ((1.0 + r) ** 10)
    val_50 = s0 - k / ((1.0 + r) ** 50)
    val_200 = s0 - k / ((1.0 + r) ** 200)
    
    assert val_10 < val_50 < val_200
    assert val_200 == pytest.approx(exact_perpetual, abs=1e-15)

def test_exercise_5_5_ii_asymmetric_joint_distribution():
    """
    Exercise 5.5(ii): joint law of the walk and its running maximum for an asymmetric walk.
    The book poses the question without an answer; the closed form follows from part (i).
    Two routes: a by-hand count (8!/(5!3!) = 56 paths, each with 5 up-steps and 3 down-steps)
    and brute-force enumeration of all 2^8 paths.
    """
    n, m, b, p = 8, 2, 2, 0.7
    by_hand = 56 * p ** 5 * (1 - p) ** 3

    assert joint_distribution_walk_and_maximum_asymmetric(n, m, b, p) == pytest.approx(by_hand)
    assert joint_distribution_walk_and_maximum_brute_force(n, m, b, p=p) == pytest.approx(by_hand)
    assert by_hand == pytest.approx(0.25412184)


# --- Chapter 6: Interest-Rate-Dependent Assets ---

def _figure_2_8_1_model() -> StochasticVolatilityModel:
    """Stock prices and interest rates of Figure 2.8.1 (p. 57), used by Exercises 2.9 and 3.5."""
    stock = {"": 4.0, "H": 8.0, "T": 2.0, "HH": 12.0, "HT": 8.0, "TH": 8.0, "TT": 2.0}
    rates = {"": 0.25, "H": 0.25, "T": 0.5}
    return StochasticVolatilityModel(stock, rates)

def test_exercise_1_9_iii_additive_stock_call():
    """
    Exercise 1.9(iii) (p. 23): S_0 = 80, +10 on each head, -10 on each tail, zero interest rate,
    European call with strike 80 expiring at time five. The book gives no answer. By hand: with
    r = 0, p_tilde_n = (1 - d_n)/(u_n - d_n) = (10/S_n)/(20/S_n) = 1/2 at every node, so
    V_0 = sum_k C(5,k)/32 * (10(2k - 5))^+ = (10*10 + 5*30 + 1*50)/32 = 9.375 (our computation).
    Route 1: the node-by-node replication algorithm of Exercise 1.9(i). Route 2: Eq. (6.2.8).
    """
    n_periods = 5
    stock = {"".join(s): 80.0 + 10.0 * (2 * "".join(s).count("H") - len(s))
             for n in range(n_periods + 1) for s in product("HT", repeat=n)}
    rates = {"".join(s): 0.0 for n in range(n_periods) for s in product("HT", repeat=n)}
    model = StochasticVolatilityModel(stock, rates)
    payoff = {w: max(stock[w] - 80.0, 0.0) for w in model.risk_neutral_measure().get_omega()}

    for prefix in rates:
        assert model.node_model(prefix).risk_neutral_prob[0] == pytest.approx(0.5)
    by_hand = sum(math.comb(5, k) / 32 * max(10.0 * (2 * k - 5), 0.0) for k in range(6))
    assert by_hand == pytest.approx(9.375)
    assert model.replicate(payoff).v0 == pytest.approx(9.375)
    assert model.interest_rate_model().price_process(payoff)[0][""] == pytest.approx(9.375)

def test_exercise_2_9_random_interest_rate_risk_neutral_pricing():
    """
    Exercise 2.9 (p. 57) on Figure 2.8.1, for V_2 = (S_2 - 7)^+. The book gives no answers; by hand
    (our computation): p_tilde_0 = 1/2, p_tilde_1(H) = 1/2, p_tilde_1(T) = 1/6, so P_tilde(HH) = 1/4,
    P_tilde(HT) = 1/4, P_tilde(TH) = 1/12, P_tilde(TT) = 5/12; V_1(H) = 12/5, V_1(T) = 1/9,
    V_0 = 226/225, Delta_0 = 103/270, Delta_1(H) = 1. Route 1: replication (Exercise 1.9).
    Route 2: the formula V_0 = E~[V_2 / ((1+r_0)(1+r_1))] of Exercise 2.9(i), summed directly.
    """
    model = _figure_2_8_1_model()
    measure = model.risk_neutral_measure()
    assert measure.path_probabilities == pytest.approx({"HH": 1/4, "HT": 1/4, "TH": 1/12, "TT": 5/12})

    payoff = {w: max(model.stock_prices[w] - 7.0, 0.0) for w in measure.get_omega()}
    result = model.replicate(payoff)
    assert result.value_grid["H"] == pytest.approx(12/5)
    assert result.value_grid["T"] == pytest.approx(1/9)
    assert result.v0 == pytest.approx(226/225)
    assert result.delta0 == pytest.approx(103/270)
    assert result.delta_grid["H"] == pytest.approx(1.0)

    direct = sum(measure.probability(w) * payoff[w] / ((1 + model.rates[""]) * (1 + model.rates[w[0]])) for w in payoff)
    assert direct == pytest.approx(226/225)
    assert model.interest_rate_model().price_process(payoff)[1] == pytest.approx({"H": 12/5, "T": 1/9})

def test_exercise_3_5_radon_nikodym_random_interest_rate():
    """
    Exercise 3.5 (p. 85): actual measure P(HH) = 4/9, P(HT) = P(TH) = 2/9, P(TT) = 1/9 (independent
    tosses with p = 2/3). By hand (our computation): Z = (9/16, 9/8, 3/8, 15/4), Z_1(H) = 3/4,
    Z_1(T) = 3/2, Z_0 = 1. The pricing formula of Exercise 3.5(iii), which never uses the
    risk-neutral measure, must reproduce the answers of Exercise 2.9(ii). The second form
    V_1(H) = E_1[Z_2 V_2](H) / (Z_1(H)(1 + r_1(H))) is also evaluated directly.
    """
    model = _figure_2_8_1_model()
    actual = CoinTossSpace(n_periods=2, p=2/3)
    assert actual.probability("HT") == pytest.approx(2/9)

    z_process = model.radon_nikodym_process(actual)
    assert z_process[2] == pytest.approx({"HH": 9/16, "HT": 9/8, "TH": 3/8, "TT": 15/4})
    assert z_process[1] == pytest.approx({"H": 3/4, "T": 3/2})
    assert z_process[0][""] == pytest.approx(1.0)

    payoff = {w: max(model.stock_prices[w] - 7.0, 0.0) for w in z_process[2]}
    prices = model.price_process_under_actual_measure(actual, payoff)
    assert prices[1] == pytest.approx({"H": 12/5, "T": 1/9})
    assert prices[0][""] == pytest.approx(226/225)

    e1_zv = actual.conditional_expectation({w: z_process[2][w] * payoff[w] for w in payoff}, 1)
    for first in "HT":
        second_form = e1_zv[first] / (z_process[1][first] * (1 + model.rates[first]))
        assert second_form == pytest.approx(prices[1][first])

# Risk-neutral path probabilities of Example 6.2.1 (p. 146), reused by Examples 6.3.9 and 6.4.3.
EXAMPLE_6_2_1_PROBS = {"HHH": 2/9, "HHT": 1/9, "HTH": 1/12, "HTT": 1/12,
                       "THH": 1/6, "THT": 1/12, "TTH": 1/8, "TTT": 1/8}

def _indicator(target: str, n_tosses: int = 3) -> dict[str, float]:
    """Random variable equal to 1 on the sequence `target` and 0 elsewhere."""
    return {"".join(s): 1.0 if "".join(s) == target else 0.0 for s in product("HT", repeat=n_tosses)}

def test_example_6_2_1_conditional_expectation_nonindependent_tosses():
    """
    Example 6.2.1 (pp. 145-150): probabilities of the sets A_{omega_1 omega_2} and A_{omega_1},
    transition probabilities (Figure 6.2.1, using the text values: see the erratum note in
    20_binomial_interest_rate_model.md), two-step conditional probabilities and the
    coefficients of E_1[X] and E_2[X], read off by applying them to indicator variables.
    """
    space = PathProbabilitySpace(EXAMPLE_6_2_1_PROBS)

    assert space.probability("HH") == pytest.approx(1/3)
    assert space.probability("HT") == pytest.approx(1/6)
    assert space.probability("TH") == pytest.approx(1/4)
    assert space.probability("TT") == pytest.approx(1/4)
    assert space.probability("H") == pytest.approx(1/2)
    assert space.probability("T") == pytest.approx(1/2)

    expected_heads = {"": 1/2, "H": 2/3, "T": 1/2, "HH": 2/3, "HT": 1/2, "TH": 2/3, "TT": 1/2}
    for prefix, p_h in expected_heads.items():
        assert space.transition_probability(prefix, "H") == pytest.approx(p_h)
        assert space.transition_probability(prefix, "T") == pytest.approx(1 - p_h)

    two_step = {"H": {"HH": 4/9, "HT": 2/9, "TH": 1/6, "TT": 1/6},
                "T": {"HH": 1/3, "HT": 1/6, "TH": 1/4, "TT": 1/4}}
    for first, table in two_step.items():
        for tail, prob in table.items():
            along_links = space.transition_probability(first, tail[0]) * space.transition_probability(first + tail[0], tail[1])
            as_ratio = space.probability(first + tail) / space.probability(first)
            assert along_links == pytest.approx(prob)
            assert as_ratio == pytest.approx(prob)
            assert space.conditional_expectation(_indicator(first + tail), 1)[first] == pytest.approx(prob)

    e2_coefficients = {"HHH": 2/3, "HHT": 1/3, "HTH": 1/2, "HTT": 1/2, "THH": 2/3, "THT": 1/3, "TTH": 1/2, "TTT": 1/2}
    for w, coefficient in e2_coefficients.items():
        assert space.conditional_expectation(_indicator(w), 2)[w[:2]] == pytest.approx(coefficient)

    for w in ("HH", "HT", "TH", "TT"):
        x_two_tosses = _indicator(w, n_tosses=2)
        expected = {"HH": 2/3, "HT": 1/3, "TH": 1/2, "TT": 1/2}[w]
        assert space.conditional_expectation(x_two_tosses, 1)[w[0]] == pytest.approx(expected)
        assert space.conditional_expectation(x_two_tosses, 2) == x_two_tosses

def _example_6_3_9_model() -> BinomialInterestRateModel:
    """Interest rates of Figure 6.3.1 on the tree and probabilities of Example 6.2.1 (p. 159)."""
    rates = {"": 0.0, "H": 1/6, "T": 2/5, "HH": 1.0, "HT": 0.0, "TH": 1/4, "TT": 1/4}
    return BinomialInterestRateModel(rates, PathProbabilitySpace(EXAMPLE_6_2_1_PROBS))

def _ho_lee_model() -> BinomialInterestRateModel:
    """Three-period Ho-Lee model of Figure 6.4.3: a = (0.05, 0.045, 0.04), b_1 = b_2 = 0.01 (p. 165)."""
    return BinomialInterestRateModel.from_head_count_rates(ho_lee_rates([0.05, 0.045, 0.04], [0.01, 0.01]), 3)

def _bdt_model() -> BinomialInterestRateModel:
    """Three-period Black-Derman-Toy model of Figure 6.5.1: a_n = 0.05/1.2^n, b_n = 1.44 (p. 172)."""
    return BinomialInterestRateModel.from_head_count_rates(
        black_derman_toy_rates([0.05 / 1.2 ** n for n in range(3)], [1.44, 1.44]), 3)

def test_exercise_6_4_caplet_hedge_with_bonds():
    """
    Exercise 6.4 (pp. 174-175): hedge of a short position in the caplet paying (R_2 - 1/3)^+ at
    time three, in the model of Example 6.3.9. The book gives V_3, V_2 and V_0 = 2/21; the answers
    to (i)-(iii) are our computations: V_1(H) = 4/21, V_1(T) = 0; at time zero, 4/3 bonds maturing
    at 2 and -20/21 in the money market; at time one, after H, -2/3 bonds maturing at 3 and 4/7 in
    the money market (after T nothing is at risk). Each step is checked through the wealth equation
    (6.2.6), and the bond the book rules out raises ValueError, which answers the "why" questions:
    B_{1,3}(H) = B_{1,3}(T) = 4/7, and the maturity-two bond pays 1 at time two whatever happens.
    """
    model = _example_6_3_9_model()
    caplet = {w: max(model.rates[w[:2]] - 1/3, 0.0) for w in model.measure.get_omega()}
    v = model.price_process(caplet)

    assert v[3]["HHH"] == pytest.approx(2/3) and v[3]["HTH"] == pytest.approx(0.0)
    assert v[2] == pytest.approx({"HH": 1/3, "HT": 0.0, "TH": 0.0, "TT": 0.0})
    assert v[1] == pytest.approx({"H": 4/21, "T": 0.0})
    assert v[0][""] == pytest.approx(2/21)

    # (ii) money market + maturity-two bond between times zero and one
    hedge_0 = model.hedge_with_bond(v[1], n=0, m=2)
    assert hedge_0.delta[""] == pytest.approx(4/3)
    assert hedge_0.money_market[""] == pytest.approx(-20/21)
    assert hedge_0.value[""] == pytest.approx(2/21)
    bond_1_2 = model.bond_price(1, 2)
    for toss in "HT":
        x_1 = hedge_0.delta[""] * bond_1_2[toss] + (1 + model.rates[""]) * hedge_0.money_market[""]
        assert x_1 == pytest.approx(v[1][toss])
    with pytest.raises(ValueError, match="cannot hedge"):
        model.hedge_with_bond(v[1], n=0, m=3)

    # (iii) money market + maturity-three bond between times one and two
    hedge_1 = model.hedge_with_bond(v[2], n=1, m=3)
    assert hedge_1.delta == pytest.approx({"H": -2/3, "T": 0.0})
    assert hedge_1.money_market == pytest.approx({"H": 4/7, "T": 0.0})
    assert hedge_1.value == pytest.approx(v[1])
    bond_2_3 = model.bond_price(2, 3)
    for w in ("HH", "HT", "TH", "TT"):
        x_2 = hedge_1.delta[w[0]] * bond_2_3[w] + (1 + model.rates[w[0]]) * hedge_1.money_market[w[0]]
        assert x_2 == pytest.approx(v[2][w])
    with pytest.raises(ValueError, match="cannot hedge"):
        model.hedge_with_bond(v[2], n=1, m=2)

def test_exercise_6_7_head_count_security_prices():
    """
    Exercise 6.7 (pp. 175-176) in the Ho-Lee and Black-Derman-Toy models, which satisfy its
    assumptions. Route 1: the recursion for psi_n(k). Route 2: E[D_n 1{#H = k}] on the full tree
    via Eq. (6.2.8). Summing over k recovers the printed bond prices B_{0,2} and B_{0,3}
    (pp. 167 and 172).
    """
    cases = [
        (ho_lee_rates([0.05, 0.045, 0.04], [0.01, 0.01]), _ho_lee_model(), 0.9071, 0.8639),
        (black_derman_toy_rates([0.05 / 1.2 ** n for n in range(3)], [1.44, 1.44]), _bdt_model(), 0.9064, 0.8620),
    ]
    for rates, model, b02_printed, b03_printed in cases:
        psi = head_count_security_prices(rates, 3)
        for n in range(4):
            for k in range(n + 1):
                indicator = {"".join(s): 1.0 if "".join(s).count("H") == k else 0.0 for s in product("HT", repeat=n)}
                assert psi[n][k] == pytest.approx(model.price_process(indicator)[0][""])
        assert sum(psi[2]) == pytest.approx(b02_printed, abs=5e-5)
        assert sum(psi[3]) == pytest.approx(b03_printed, abs=5e-5)

def _sequences(n: int) -> list[str]:
    return ["".join(s) for s in product("HT", repeat=n)]

def test_example_6_3_9_bond_prices_and_cap():
    """
    Example 6.3.9 (pp. 158-160): Table 6.1 (discount factors), the bond prices at times zero,
    one and two, and the three-period cap with K = 1/3: caplets 0, 1/42 and 2/21 (Eq. 6.3.10),
    Cap_3 = 5/42. Route 1: cap_price (Eq. 6.3.7 through Eq. 6.2.8). Route 2: the book's own sum
    of D_n (R_{n-1} - 1/3)^+ weighted by P{A_{omega_1 omega_2}}.
    """
    model = _example_6_3_9_model()
    discount = model.discount_process()
    table_6_1 = {"HH": (1, 6/7, 3/7), "HT": (1, 6/7, 6/7), "TH": (1, 5/7, 4/7), "TT": (1, 5/7, 4/7)}
    for w2, (d1, d2, d3) in table_6_1.items():
        assert discount[1][w2[0]] == pytest.approx(d1)
        assert discount[2][w2] == pytest.approx(d2)
        assert discount[3][w2 + "H"] == pytest.approx(d3)

    assert model.bond_price(0, 1)[""] == pytest.approx(1.0)
    assert model.bond_price(0, 2)[""] == pytest.approx(11/14)
    assert model.bond_price(0, 3)[""] == pytest.approx(4/7)
    assert model.bond_price(1, 2) == pytest.approx({"H": 6/7, "T": 5/7})
    assert model.bond_price(1, 3) == pytest.approx({"H": 4/7, "T": 4/7})
    assert model.bond_price(2, 3) == pytest.approx({"HH": 1/2, "HT": 1.0, "TH": 4/5, "TT": 4/5})

    K = 1/3
    assert [caplet_price(model, K, n) for n in (1, 2, 3)] == pytest.approx([0.0, 1/42, 2/21])
    assert cap_price(model, K, 3) == pytest.approx(5/42)
    # D_n and R_{n-1} depend on at most the first two tosses, so the book weights them by P{A_{omega_1 omega_2}}.
    by_the_book = sum(model.measure.probability(w2) * discount[n][(w2 + "H")[:n]] * max(model.rates[w2[:n - 1]] - K, 0.0)
                      for n in (1, 2, 3) for w2 in ("HH", "HT", "TH", "TT"))
    assert by_the_book == pytest.approx(5/42)

def test_exercise_6_2_static_hedge_is_a_martingale():
    """
    Exercise 6.2 (p. 174) on the model of Example 6.3.9. The asset is the zero-coupon bond maturing
    at 3, delivered at m = 2. The static hedge of Theorem 6.3.2, set up at time n, holds one share of
    the asset and is short S_n / B_{n,m} bonds maturing at m; its discounted value
    D_k (S_k - (S_n / B_{n,m}) B_{k,m}), k = n, ..., m, must be a martingale, start at zero and end
    at S_m - For_{n,m}, the amount owed on the forward contract.
    """
    model = _example_6_3_9_model()
    asset = model.bond_price_process(3)
    discount = model.discount_process()
    m = 2
    for n in (0, 1):
        shorted = forward_price(model, asset, n, m)
        portfolio = []
        for k in range(n, m + 1):
            bond = model.bond_price(k, m)
            portfolio.append({p: discount[k][p] * (asset[k][p] - shorted[p[:n]] * bond[p]) for p in _sequences(k)})
        assert all(v == pytest.approx(0.0, abs=1e-12) for v in portfolio[0].values())
        for j in range(len(portfolio) - 1):
            expected = model.measure.conditional_expectation(portfolio[j + 1], n + j)
            for prefix, value in portfolio[j].items():
                assert value == pytest.approx(expected[prefix])
        for w in _sequences(m):
            assert portfolio[-1][w] / discount[m][w] == pytest.approx(asset[m][w] - shorted[w[:n]])

def test_exercise_6_3_price_of_a_rate_payment():
    """
    Exercise 6.3 (p. 174) on the model of Example 6.3.9: the risk-neutral price
    (1/D_n) E_n[D_{m+1} R_m] equals B_{n,m} - B_{n,m+1} (Theorem 6.3.5) for 0 <= n <= m <= 2.
    """
    model = _example_6_3_9_model()
    for m in range(3):
        prices = model.price_process({w: model.rates[w[:m]] for w in _sequences(m + 1)})
        for n in range(m + 1):
            theorem = rate_payment_price(model, n, m)
            for prefix in theorem:
                assert prices[n][prefix] == pytest.approx(theorem[prefix])

def test_example_6_4_3_caplet_under_forward_measure():
    """
    Example 6.4.3 (pp. 162-165): Z_{3,3} = (3/4, 3/2, 1, 1), the table of P^3, the P^3 transition
    probabilities of Figure 6.4.1, the P^3 martingale E^3_n[V_3] of Figure 6.4.2 for the caplet
    V_3 = (R_2 - 1/3)^+, and V_0 = B_{0,3} E^3[V_3] = (4/7)(1/6) = 2/21, which agrees with (6.3.10).
    """
    model = _example_6_3_9_model()
    z = forward_radon_nikodym_process(model, 3)
    assert z[3] == pytest.approx({w: {"HH": 3/4, "HT": 3/2, "TH": 1.0, "TT": 1.0}[w[:2]] for w in _sequences(3)})

    p3 = forward_measure(model, 3)
    table = {"HHH": 1/6, "HHT": 1/12, "HTH": 1/8, "HTT": 1/8, "THH": 1/6, "THT": 1/12, "TTH": 1/8, "TTT": 1/8}
    assert p3.path_probabilities == pytest.approx(table)
    heads = {"": 1/2, "H": 1/2, "T": 1/2, "HH": 2/3, "HT": 1/2, "TH": 2/3, "TT": 1/2}
    for prefix, p_h in heads.items():
        assert p3.transition_probability(prefix, "H") == pytest.approx(p_h)

    caplet = {w: max(model.rates[w[:2]] - 1/3, 0.0) for w in _sequences(3)}
    martingale = [p3.conditional_expectation(caplet, n) for n in range(4)]
    assert martingale[2] == pytest.approx({"HH": 2/3, "HT": 0.0, "TH": 0.0, "TT": 0.0})
    assert martingale[1] == pytest.approx({"H": 1/3, "T": 0.0})
    assert martingale[0][""] == pytest.approx(1/6)
    assert is_martingale(p3, martingale)
    assert model.bond_price(0, 3)[""] * martingale[0][""] == pytest.approx(2/21)
    assert caplet_price(model, 1/3, 3) == pytest.approx(2/21)

def test_example_6_4_4_ho_lee_model():
    """
    Example 6.4.4 (pp. 165-169): the computations of Examples 6.3.9 and 6.4.3 in the Ho-Lee model.
    Values printed with four decimals are compared within 5e-5, those with six within 5e-7. The
    corrected readings of the two misprinted tables (row "HT" for "TT", R_2(TT) = 0 and
    P(TTT) = 1/4) are documented in 22_forward_measures.md.
    """
    model = _ho_lee_model()
    assert model.rates == pytest.approx({"": 0.05, "H": 0.055, "T": 0.045, "HH": 0.06, "HT": 0.05, "TH": 0.05, "TT": 0.04})
    discount = model.discount_process()
    table = {"HH": (0.9524, 0.9027, 0.8516), "HT": (0.9524, 0.9027, 0.8597),
             "TH": (0.9524, 0.9114, 0.8680), "TT": (0.9524, 0.9114, 0.8763)}
    for w2, (d1, d2, d3) in table.items():
        assert discount[1][w2[0]] == pytest.approx(d1, abs=5e-5)
        assert discount[2][w2] == pytest.approx(d2, abs=5e-5)
        assert discount[3][w2 + "T"] == pytest.approx(d3, abs=5e-5)

    four = dict(abs=5e-5)
    assert model.bond_price(0, 1)[""] == pytest.approx(0.9524, **four)
    assert model.bond_price(0, 2)[""] == pytest.approx(0.9071, **four)
    assert model.bond_price(0, 3)[""] == pytest.approx(0.8639, **four)
    assert model.bond_price(1, 2) == pytest.approx({"H": 0.9479, "T": 0.9569}, **four)
    assert model.bond_price(1, 3) == pytest.approx({"H": 0.8985, "T": 0.9158}, **four)
    assert model.bond_price(2, 3) == pytest.approx({"HH": 0.9434, "HT": 0.9524, "TH": 0.9524, "TT": 0.9615}, **four)

    assert [caplet_price(model, 0.05, n) for n in (1, 2, 3)] == pytest.approx([0.0, 0.002257, 0.002129], abs=5e-7)
    assert cap_price(model, 0.05, 3) == pytest.approx(0.004386, abs=5e-7)

    z = forward_radon_nikodym_process(model, 3)[3]
    for w2, value in {"HH": 0.9858, "HT": 0.9952, "TH": 1.0047, "TT": 1.0144}.items():
        assert z[w2 + "H"] == pytest.approx(value, **four)
    p3 = forward_measure(model, 3)
    for w2, value in {"HH": 0.1232, "HT": 0.1244, "TH": 0.1256, "TT": 0.1268}.items():
        assert p3.probability(w2 + "H") == pytest.approx(value, **four)
        assert p3.probability(w2 + "T") == pytest.approx(value, **four)
    for prefix, p_h in {"": 0.4952, "H": 0.4976, "T": 0.4976, "HH": 0.5, "HT": 0.5, "TH": 0.5, "TT": 0.5}.items():
        assert p3.transition_probability(prefix, "H") == pytest.approx(p_h, **four)

    caplet = {w: max(model.rates[w[:2]] - 0.05, 0.0) for w in _sequences(3)}
    martingale = [p3.conditional_expectation(caplet, n) for n in range(4)]
    assert martingale[2]["HH"] == pytest.approx(0.01)
    assert martingale[1] == pytest.approx({"H": 0.004976, "T": 0.0}, abs=5e-7)
    assert martingale[0][""] == pytest.approx(0.002464, abs=5e-7)
    assert model.bond_price(0, 3)[""] * martingale[0][""] == pytest.approx(0.002129, abs=5e-7)

def test_exercise_6_5_forward_rate_martingale_ho_lee():
    """
    Exercise 6.5(ii) (p. 175) in the Ho-Lee model of Example 6.4.4. The book gives no answer; our
    recomputation gives F_{0,2} = 0.04993, F_{1,2}(H) = 0.05498 and F_{1,2}(T) = 0.04498. The
    martingale property E^3[F_{1,2}] = F_{0,2} of Exercise 6.5(i) holds, and so does the last step
    E^3_1[F_{2,2}] = F_{1,2}, with F_{2,2} = R_2 (p. 155).
    """
    model = _ho_lee_model()
    f02 = forward_rate(model, 0, 2)[""]
    f12 = forward_rate(model, 1, 2)
    assert f02 == pytest.approx(0.04993, abs=5e-6)
    assert f12 == pytest.approx({"H": 0.05498, "T": 0.04498}, abs=5e-6)

    p3 = forward_measure(model, 3)
    assert p3.expectation(f12) == pytest.approx(f02)
    f22 = forward_rate(model, 2, 2)
    assert f22 == pytest.approx({p: model.rates[p] for p in _sequences(2)})
    assert p3.conditional_expectation(f22, 1) == pytest.approx(f12)

def test_example_6_5_5_black_derman_toy_model():
    """
    Example 6.5.5 (pp. 172-173): rates of Figure 6.5.1, bond prices, forward rates F_{n,2} and
    futures prices Fut_{n,3} = E_n[R_2], with every futures price above the corresponding forward
    rate (Remark 6.5.4). The printed F_{0,2} = 0.05147 is not reproducible: Eq. (6.3.3) gives 0.05143,
    as do E[D_3 R_2] / B_{0,3} and the martingale property E^3[F_{1,2}] = F_{0,2} of Exercise 6.5(i);
    the four-decimal printed bond prices give 0.05151. The test uses the recomputed value (see the
    note in 23_futures.md).
    """
    model = _bdt_model()
    expected_rates = {"": 0.05, "H": 0.06, "T": 0.04167, "HH": 0.072, "HT": 0.05, "TH": 0.05, "TT": 0.03472}
    assert model.rates == pytest.approx(expected_rates, abs=5e-6)

    four = dict(abs=5e-5)
    assert model.bond_price(0, 2)[""] == pytest.approx(0.9064, **four)
    assert model.bond_price(0, 3)[""] == pytest.approx(0.8620, **four)
    assert model.bond_price(1, 2) == pytest.approx({"H": 0.9434, "T": 0.9600}, **four)
    assert model.bond_price(1, 3) == pytest.approx({"H": 0.8893, "T": 0.9210}, **four)

    f12 = forward_rate(model, 1, 2)
    assert f12 == pytest.approx({"H": 0.06089, "T": 0.04231}, abs=5e-6)
    f02 = forward_rate(model, 0, 2)[""]
    assert f02 == pytest.approx(0.05143, abs=5e-6)
    assert f02 != pytest.approx(0.05147, abs=5e-6)
    discount = model.discount_process()
    assert model.measure.expectation({w: discount[3][w] * model.rates[w[:2]] for w in _sequences(3)}) \
        / model.bond_price(0, 3)[""] == pytest.approx(f02)
    assert forward_measure(model, 3).expectation(f12) == pytest.approx(f02)
    assert (0.9064 - 0.8620) / 0.8620 == pytest.approx(0.05151, abs=5e-6)

    fut = futures_price(model, {w: model.rates[w[:2]] for w in _sequences(3)})
    assert fut[0][""] == pytest.approx(0.05168, abs=5e-6)
    assert fut[1] == pytest.approx({"H": 0.06100, "T": 0.04236}, abs=5e-6)
    assert f02 < fut[0][""]
    assert all(f12[p] < fut[1][p] for p in "HT")

def test_exercise_6_6_forward_positions_and_futures():
    """
    Exercise 6.6 (p. 175; the futures price is E_n[S_m], see the erratum note in 23_futures.md).
    (i) A long forward position taken at n (delivery price For_{n,m}) and sold at n+1 generates the
    cash flow S_{n+1} - S_n B_{n+1,m} / B_{n,m}: checked against the risk-neutral value at n+1 of the
    contract paying S_m - For_{n,m}, in the model of Example 6.3.9 with the bond maturing at 3 as the
    asset and m = 2. (ii) With the constant rate of the Chapter 1 model and its stock as the asset,
    (1+r)^(m-n-1) such positions generate exactly Fut_{n+1,m} - Fut_{n,m}.
    """
    model = _example_6_3_9_model()
    asset = model.bond_price_process(3)
    m = 2
    for n in range(m):
        K = forward_price(model, asset, n, m)
        value_next = model.price_process({w: asset[m][w] - K[w[:n]] for w in _sequences(m)})[n + 1]
        bond_now, bond_next = model.bond_price(n, m), model.bond_price(n + 1, m)
        for w in _sequences(n + 1):
            cash_flow = asset[n + 1][w] - asset[n][w[:n]] * bond_next[w] / bond_now[w[:n]]
            assert value_next[w] == pytest.approx(cash_flow)

    stock = BinomialStockModel(s0=4.0, u=2.0, d=0.5, r=0.25)
    constant = BinomialInterestRateModel.from_head_count_rates(lambda n, k: stock.r, 3, p_tilde=stock.risk_neutral_prob[0])
    stock_process = [{p: stock.price_path(p)[-1] for p in _sequences(n)} for n in range(4)]
    m = 3
    fut = futures_price(constant, stock_process[m])
    for n in range(m):
        bond_now, bond_next = constant.bond_price(n, m), constant.bond_price(n + 1, m)
        for w in _sequences(n + 1):
            cash_flow = stock_process[n + 1][w] - stock_process[n][w[:n]] * bond_next[w] / bond_now[w[:n]]
            assert (1 + stock.r) ** (m - n - 1) * cash_flow == pytest.approx(fut[n + 1][w] - fut[n][w[:n]])