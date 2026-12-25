import pytest
import numpy as np
from binomial_pricer.payoffs import Payoff, EuropeanCall, EuropeanPut, Forward, LookbackOption, PathDependentPayoff, AsianOption, DelayedAsianOption

def test_payoff_abc_cannot_be_instantiated_directly():
    """Payoff is abstract: a concrete payoff must implement compute()."""
    with pytest.raises(TypeError):
        Payoff()

class TestEuropeanCall:
    def test_in_the_money(self):
        """European call (p. 3): (S_N - K)^+ = (8 - 5)^+ = 3."""
        assert EuropeanCall(strike=5.0).compute(np.array([4.0, 8.0])) == 3.0
    def test_out_of_the_money(self):
        """European call: (S_N - K)^+ = 0 when S_N < K."""
        assert EuropeanCall(strike=5.0).compute(np.array([4.0, 2.0])) == 0.0

class TestEuropeanPut:
    def test_in_the_money(self):
        """European put (p. 5): (K - S_N)^+ = (5 - 2)^+ = 3."""
        assert EuropeanPut(strike=5.0).compute(np.array([4.0, 2.0])) == 3.0
    def test_out_of_the_money(self):
        """European put: (K - S_N)^+ = 0 when S_N > K."""
        assert EuropeanPut(strike=5.0).compute(np.array([4.0, 8.0])) == 0.0

class TestForward:
    def test_can_be_negative(self):
        """Forward contract (p. 5): the payoff S_N - K can be negative."""
        assert Forward(delivery_price=5.0).compute(np.array([4.0, 2.0])) == -3.0
    def test_can_be_positive(self):
        """Forward contract (p. 5): S_N - K = 3 when S_N = 8 and K = 5."""
        assert Forward(delivery_price=5.0).compute(np.array([4.0, 8.0])) == 3.0

class TestLookbackOption:
    def test_compute_manual_path_htt(self):
        """V3(HTT) from Example 1.2.4 evaluated in isolation."""
        payoff = LookbackOption()
        path = np.array([4.0, 8.0, 4.0, 2.0])
        assert payoff.compute(path) == 6.0

class TestPathDependentPayoffHooks:
    def test_hooks_called_in_correct_order(self):
        """PathDependentPayoff.compute runs initial_aggregate, update_aggregate and terminal_value along the path."""
        class DummyPayoff(PathDependentPayoff):
            def initial_aggregate(self, s0: float) -> float:
                self.init_called = True
                return s0
                
            def update_aggregate(self, aggregate: float, s_next: float) -> float:
                self.update_called = True
                return aggregate + s_next
                
            def terminal_value(self, s_final: float, aggregate_final: float) -> float:
                self.terminal_called = True
                return aggregate_final * s_final

        dummy = DummyPayoff()
        path = np.array([2.0, 3.0])
        res = dummy.compute(path)
        
        assert getattr(dummy, "init_called", False)
        assert getattr(dummy, "update_called", False)
        assert getattr(dummy, "terminal_called", False)
        assert res == 15.0 

class TestAsianOption:
    def test_compute_manual_path_hth(self):
        """Isolated manual HTH path: S=[4, 8, 4, 8], Y_3=24. Payoff = max(24/4 - 4, 0) = 2.0."""
        payoff = AsianOption(strike=4.0, n_periods=3)
        path = np.array([4.0, 8.0, 4.0, 8.0])
        assert payoff.compute(path) == 2.0

class TestDelayedAsianOption:
    def test_compute_manual_path_hth(self):
        """
        Isolated manual HTH path for M=1. Exercise 2.14 logic.
        Path: S=[4, 8, 4, 8]. Average of S2, S3 is (4+8)/2 = 6. Payoff = max(6 - 4, 0) = 2.0.
        """
        payoff = DelayedAsianOption(strike=4.0, n_periods=3, m_delay=1)
        path = np.array([4.0, 8.0, 4.0, 8.0])
        assert payoff.compute(path) == 2.0

    def test_compute_manual_path_hth_without_delay(self):
        """
        Isolated manual HTH path for M=0. Exercise 2.14 sums S_{M+1}, ..., S_N, so S_0 is
        excluded even when M=0: average of S1, S2, S3 is (8+4+8)/3 = 20/3. Payoff = 20/3 - 4 = 8/3.
        """
        payoff = DelayedAsianOption(strike=4.0, n_periods=3, m_delay=0)
        path = np.array([4.0, 8.0, 4.0, 8.0])
        assert payoff.compute(path) == pytest.approx(8.0 / 3.0)

    def test_without_delay_differs_from_exercise_1_8_asian_option(self):
        """With M=0 the delayed average (S1+...+SN)/N is not the Exercise 1.8 average (S0+...+SN)/(N+1)."""
        path = np.array([4.0, 8.0, 4.0, 8.0])
        delayed = DelayedAsianOption(strike=4.0, n_periods=3, m_delay=0).compute(path)
        standard = AsianOption(strike=4.0, n_periods=3).compute(path)
        assert delayed != pytest.approx(standard)