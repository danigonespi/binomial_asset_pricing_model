from abc import ABC, abstractmethod
import numpy as np
from typing import Any


class Payoff(ABC):
    """
    Base class of every derivative payoff. A payoff is a function of the price
    path S_0, ..., S_N; the three hooks below let the reduced-state engines
    (Section 1.3) evaluate it from a state (S_n, aggregate_n) instead of the path.
    """

    def initial_aggregate(self, s0: float) -> Any:
        """
        Aggregate carried by the state at time zero. Path-independent payoffs
        need none, so the default is None.
        """
        return None

    def update_aggregate(self, aggregate: Any, s_next: float) -> Any:
        """
        Aggregate at time n+1 from the aggregate at time n and S_{n+1}. Path-independent
        payoffs need none, so the default is None.
        """
        return None

    def terminal_value(self, s_final: float, aggregate_final: Any) -> float:
        """
        Payoff evaluated from the final state. By default, path-independent payoffs
        evaluate only the final price.
        """
        return self.compute(np.array([s_final]))

    @abstractmethod
    def compute(self, path: np.ndarray) -> float:
        """
        Calculates the derivative payoff.
        Although in the one-period model only the final price is evaluated,
        the signature requires the complete path [S_0, ..., S_N] to keep
        the interface compatible with path-dependent options (see PathDependentPayoff).
        """
        pass


class PathDependentPayoff(Payoff, ABC):
    """
    Payoff reducible to a state (S_n, aggregate_n). compute()
    is implemented only once here from three hooks, so that
    ReducedStateEngine (Section 1.3) can never silently diverge from this
    reference version -- see test_cross_validation_* in test_engines.py.
    """

    @abstractmethod
    def initial_aggregate(self, s0: float) -> float:
        pass

    @abstractmethod
    def update_aggregate(self, aggregate: float, s_next: float) -> float:
        pass

    @abstractmethod
    def terminal_value(self, s_final: float, aggregate_final: float) -> float:
        pass

    def compute(self, path: np.ndarray) -> float:
        """
        Reference evaluation on the full path: runs the aggregate through the path
        with the hooks and applies terminal_value at the end.
        """
        agg = self.initial_aggregate(path[0])
        for s in path[1:]:
            agg = self.update_aggregate(agg, s)
        return self.terminal_value(path[-1], agg)


class EuropeanCall(Payoff):
    """
    European call with strike K, paying (S_N - K)^+ at expiration (Example 1.1.1).
    """

    def __init__(self, strike: float) -> None:
        self.strike = strike

    def compute(self, path: np.ndarray) -> float:
        """
        European call option payoff: max(S_N - K, 0).
        """
        return max(path[-1] - self.strike, 0.0)


class EuropeanPut(Payoff):
    """
    European put with strike K, paying (K - S_N)^+ at expiration (Example 1.3.1).
    """

    def __init__(self, strike: float) -> None:
        self.strike = strike

    def compute(self, path: np.ndarray) -> float:
        """
        European put option payoff: max(K - S_N, 0).
        """
        return max(self.strike - path[-1], 0.0)


class Forward(Payoff):
    """
    Forward contract with delivery price K, paying S_N - K at the delivery date
    (Exercise 2.11).
    """

    def __init__(self, delivery_price: float) -> None:
        self.delivery_price = delivery_price

    def compute(self, path: np.ndarray) -> float:
        """
        Forward contract payoff: S_N - K.
        """
        return path[-1] - self.delivery_price


class LookbackOption(PathDependentPayoff):
    """
    Lookback option paying M_N - S_N, with M_n = max(S_0, ..., S_n) the running
    maximum carried as the aggregate. Example 1.2.4.
    """

    def initial_aggregate(self, s0: float) -> float:
        """
        M_0 = S_0.
        """
        return s0

    def update_aggregate(self, aggregate: float, s_next: float) -> float:
        """
        M_{n+1} = max(M_n, S_{n+1}).
        """
        return max(aggregate, s_next)

    def terminal_value(self, s_final: float, aggregate_final: float) -> float:
        """
        Payoff M_N - S_N.
        """
        return aggregate_final - s_final


class AsianOption(PathDependentPayoff):
    """
    Asian call paying max(Y_N / (N+1) - K, 0), with Y_n = S_0 + ... + S_n the running
    sum carried as the aggregate. Exercise 1.8.
    """

    def __init__(self, strike: float, n_periods: int) -> None:
        self.strike = strike
        self.n_periods = n_periods

    def initial_aggregate(self, s0: float) -> float:
        """
        Y_0 = S_0.
        """
        return s0

    def update_aggregate(self, aggregate: float, s_next: float) -> float:
        """
        Y_{n+1} = Y_n + S_{n+1}.
        """
        return aggregate + s_next

    def terminal_value(self, s_final: float, aggregate_final: float) -> float:
        """
        Payoff max(Y_N / (N+1) - K, 0).
        """
        return max(aggregate_final / (self.n_periods + 1) - self.strike, 0.0)


class DelayedAsianOption(PathDependentPayoff):
    """
    Asian option with delayed averaging (starts at M+1). Exercise 2.14.
    The state aggregate is a tuple (n, Y_n) to track time and the running sum,
    with Y_n = 0 for 0 <= n <= M and Y_n = S_{M+1} + ... + S_n for n >= M+1.
    """

    def __init__(self, strike: float, n_periods: int, m_delay: int) -> None:
        self.strike = strike
        self.n_periods = n_periods
        self.m_delay = m_delay

    def initial_aggregate(self, s0: float) -> tuple[int, float]:
        """
        At step n=0 the running sum is 0 for every M, because the average
        starts at S_{M+1}: S_0 never enters it, not even when M=0.
        Exercise 2.14(i).
        """
        return (0, 0.0)

    def update_aggregate(self, aggregate: tuple[int, float], s_next: float) -> tuple[int, float]:
        """
        Increments the step counter. If the next step is strictly greater than M,
        the stock price is added to the running sum.
        """
        n, current_sum = aggregate
        next_n = n + 1

        if next_n > self.m_delay:
            return (next_n, current_sum + s_next)
        return (next_n, 0.0)

    def terminal_value(self, s_final: float, aggregate_final: tuple[int, float]) -> float:
        """
        Payoff max(Y_N / (N - M) - K, 0).
        """
        _, final_sum = aggregate_final
        n_terms = self.n_periods - self.m_delay
        if n_terms <= 0:
            return 0.0
        return max(final_sum / n_terms - self.strike, 0.0)


class RunningAveragePut(PathDependentPayoff):
    """
    Put option on the running average price: max(K - 1/(n+1) sum_{j=0}^n S_j, 0).
    Required for Exercise 4.3.

    Design Note: The engine's `terminal_value` hook does not receive the
    current step `n`. To evaluate the intrinsic value dynamically at every
    node without altering the existing API signatures (which would break
    compatibility with Chapters 1-3), we store `n` directly inside the
    aggregate state as a tuple: (n_step, running_sum).
    """

    def __init__(self, strike: float) -> None:
        self.strike = strike

    def initial_aggregate(self, s0: float) -> tuple[int, float]:
        """
        At step 0, n=0 and the running sum is exactly S_0.
        """
        return (0, s0)

    def update_aggregate(self, aggregate: tuple[int, float], s_next: float) -> tuple[int, float]:
        """
        Increments the step counter and adds S_{n+1} to the running sum.
        """
        n_step, current_sum = aggregate
        return (n_step + 1, current_sum + s_next)

    def terminal_value(self, s_final: float, aggregate_final: tuple[int, float]) -> float:
        """
        Evaluates the intrinsic value at whatever step n the engine is currently at.
        The denominator for the average is n + 1 (since it starts at 0).
        """
        n_step, running_sum = aggregate_final
        return max(self.strike - running_sum / (n_step + 1), 0.0)
