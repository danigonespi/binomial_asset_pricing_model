import itertools
import math
from dataclasses import dataclass, field


def _sequences(n: int) -> list[str]:
    """All 2^n sequences of n coin tosses, from HH...H to TT...T (the empty sequence if n = 0)."""
    return ["".join(seq) for seq in itertools.product("HT", repeat=n)]


@dataclass(frozen=True)
class CoinTossSpace:
    """
    Formalizes the finite probability space for the multiperiod binomial model.
    Encapsulates Omega and the probability measure P (Sections 2.1 and 2.2).
    """
    n_periods: int
    p: float

    def __post_init__(self) -> None:
        """
        Validates the domain of the probability measure constraints.
        Probability strictly bounded in (0, 1) per Section 2.3 domain of validity.
        """
        if not (0.0 < self.p < 1.0):
            raise ValueError(f"Probability p must be in (0, 1). Got {self.p}")

    @property
    def q(self) -> float:
        """
        Probability of a tail on each toss, q = 1 - p.
        """
        return 1.0 - self.p

    def get_omega(self) -> list[str]:
        """
        Sample space Omega - a nonempty finite set whose elements omega
        represent the possible outcomes. 
        Uses Eq. (2.1.1).
        """
        if self.n_periods == 0:
            return [""]
        return ["".join(seq) for seq in itertools.product("HT", repeat=self.n_periods)]

    def probability(self, omega: str) -> float:
        """
        Probability measure assigning to each path in Omega a probability.
        Generalizes the enumeration of Eq. (2.1.2) to N periods, using the
        compact p^#H * q^#T notation formalized in Eq. (2.3.6).
        """
        h_count = omega.count('H')
        t_count = omega.count('T')
        return (self.p ** h_count) * (self.q ** t_count)

    def event_probability(self, event: set[str]) -> float:
        """
        Probability of an event A (any subset of Omega).
        Uses Eq. (2.1.5).
        """
        return sum(self.probability(w) for w in event)

    def distribution(self, x: dict[str, float]) -> dict[float, float]:
        """
        Distribution of a random variable X: probabilities that X takes
        each of its possible values, denoted P{X=j}.
        (p. 28-29, conceptually described).
        """
        dist: dict[float, float] = {}
        for omega, value in x.items():
            prob = self.probability(omega)
            dist[value] = dist.get(value, 0.0) + prob
        return dist

    def conditional_expectation(self, x: dict[str, float], n: int) -> dict[str, float]:
        """
        Conditional expectation of X based on information at time n.
        Uses Definition 2.3.1 and Eq. (2.3.6). Also satisfies Eq. (2.3.8) when n=N.
        """
        if not x:
            return {}
            
        m = len(next(iter(x.keys())))
        if any(len(k) != m for k in x):
            raise ValueError("All keys in x must have the same length -- X must be a random variable defined at a single, uniform time.")
        if not (0 <= n <= m <= self.n_periods):
            raise ValueError(f"Time index n={n} must be <= m={m} <= N={self.n_periods}")

        result = {}
        prefixes = [""] if n == 0 else ["".join(seq) for seq in itertools.product("HT", repeat=n)]
        continuations = [""] if n == m else ["".join(seq) for seq in itertools.product("HT", repeat=m - n)]

        for prefix in prefixes:
            expected_val = 0.0
            for cont in continuations:
                prob = self.probability(cont)
                expected_val += prob * x[prefix + cont]
            result[prefix] = expected_val
            
        return result

    def expectation(self, x: dict[str, float]) -> float:
        """
        Expectation of X (unconditional expectation).
        Uses Definition 2.2.4 and Eq. (2.3.7).
        """
        return self.conditional_expectation(x, 0)[""]

    def variance(self, x: dict[str, float]) -> float:
        """
        Variance of X (p. 29-30).
        Var(X) = E[(X - EX)^2]
        """
        ex = self.expectation(x)
        var_x = {omega: (val - ex)**2 for omega, val in x.items()}
        return self.expectation(var_x)


@dataclass(frozen=True)
class PathProbabilitySpace:
    """
    Finite probability space Omega_N with a measure under which the coin tosses
    need not be independent (Section 6.2, p. 144). The measure is given by the
    probability of each of the 2^N sequences of N tosses, and conditional
    expectations follow Definition 6.2.2. It exposes the same interface as
    CoinTossSpace (n_periods, get_omega, probability, conditional_expectation),
    so the validators of stochastic_properties accept it unchanged.
    """
    path_probabilities: dict[str, float]
    _cylinder_probabilities: dict[str, float] = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        """
        Validates the measure: every sequence of N tosses has strictly positive
        probability (Definition 6.2.2, p. 150) and the probabilities sum to one.
        Precomputes P{omega_1 ... omega_n = prefix} for every prefix of length n <= N.
        """
        if not self.path_probabilities:
            raise ValueError("path_probabilities must not be empty.")

        lengths = {len(w) for w in self.path_probabilities}
        if len(lengths) != 1:
            raise ValueError(f"All sequences must have the same length N. Got lengths {sorted(lengths)}.")
        n_periods = lengths.pop()

        expected = set(_sequences(n_periods))
        received = set(self.path_probabilities)
        if received != expected:
            raise ValueError(
                f"path_probabilities must contain every sequence of {n_periods} tosses "
                f"(missing={sorted(expected - received)}, unexpected={sorted(received - expected)})."
            )

        for w, prob in self.path_probabilities.items():
            if not prob > 0.0:
                raise ValueError(f"Every sequence must have strictly positive probability (P({w})={prob}).")

        total = sum(self.path_probabilities.values())
        if not math.isclose(total, 1.0, rel_tol=1e-9, abs_tol=1e-12):
            raise ValueError(f"Path probabilities must sum to 1. Got {total}.")

        cylinders = dict(self.path_probabilities)
        for n in range(n_periods - 1, -1, -1):
            for prefix in _sequences(n):
                cylinders[prefix] = cylinders[prefix + "H"] + cylinders[prefix + "T"]

        object.__setattr__(self, "path_probabilities", dict(self.path_probabilities))
        object.__setattr__(self, "_cylinder_probabilities", cylinders)

    @classmethod
    def from_transition_probabilities(cls, p_heads: dict[str, float]) -> "PathProbabilitySpace":
        """
        Builds the measure from the transition probabilities
        p_heads[omega_1 ... omega_n] = P{omega_{n+1} = H | omega_1 ... omega_n},
        given for every sequence of length 0 <= n <= N-1. The probability of each
        path is the product of the transition probabilities along its links, as
        in Figure 6.2.1 (Example 6.2.1, p. 148).
        """
        n_periods = max((len(prefix) for prefix in p_heads), default=-1) + 1
        expected = {prefix for n in range(n_periods) for prefix in _sequences(n)}
        received = set(p_heads)
        if received != expected:
            raise ValueError(
                f"p_heads must contain every sequence of length 0..{n_periods - 1} "
                f"(missing={sorted(expected - received)}, unexpected={sorted(received - expected)})."
            )
        for prefix, p in p_heads.items():
            if not (0.0 < p < 1.0):
                raise ValueError(f"Transition probabilities must be in (0, 1) (p_heads['{prefix}']={p}).")

        path_probabilities = {}
        for w in _sequences(n_periods):
            prob = 1.0
            for n, toss in enumerate(w):
                p = p_heads[w[:n]]
                prob *= p if toss == "H" else 1.0 - p
            path_probabilities[w] = prob
        return cls(path_probabilities)

    @classmethod
    def from_coin_toss_space(cls, space: CoinTossSpace) -> "PathProbabilitySpace":
        """
        Independent tosses with constant probability p (Sections 2.1-2.3), recast as
        a special case of the general measure. Uses Eq. (2.3.6) for each path.
        """
        return cls({w: space.probability(w) for w in space.get_omega()})

    @property
    def n_periods(self) -> int:
        """
        Number N of coin tosses, the length of every sequence in Omega.
        """
        return len(next(iter(self.path_probabilities)))

    def get_omega(self) -> list[str]:
        """
        Sample space Omega of all 2^N sequences of N coin tosses (p. 144).
        """
        return _sequences(self.n_periods)

    def probability(self, omega: str) -> float:
        """
        Probability P{omega_1 ... omega_n = omega} that the first n tosses form the
        sequence omega, for 0 <= n <= N. For n = N it is the probability of the
        sequence itself; for n < N it is the probability of the set of outcomes that
        begin with omega, such as P{A_HH} = 1/3 in Example 6.2.1 (p. 146).
        """
        if omega not in self._cylinder_probabilities:
            raise ValueError(f"'{omega}' is not a sequence of at most N={self.n_periods} tosses.")
        return self._cylinder_probabilities[omega]

    def event_probability(self, event: set[str]) -> float:
        """
        Probability of an event A (any subset of Omega).
        Uses Eq. (2.1.5).
        """
        return sum(self.path_probabilities[w] for w in event)

    def transition_probability(self, prefix: str, toss: str) -> float:
        """
        Transition probability P{omega_{n+1} = toss | omega_1 ... omega_n = prefix}
        of traversing one link of the tree (Example 6.2.1, p. 148).
        """
        if toss not in ("H", "T"):
            raise ValueError(f"Unrecognized coin: {toss}")
        if len(prefix) >= self.n_periods:
            raise ValueError(f"The prefix must have fewer than N={self.n_periods} tosses (got '{prefix}').")
        return self.probability(prefix + toss) / self.probability(prefix)

    def conditional_expectation(self, x: dict[str, float], n: int) -> dict[str, float]:
        """
        Conditional expectation E_n[X] based on the information at time n.
        Uses Definition 6.2.2 (p. 150): the conditional probability of each
        continuation is a ratio of path probabilities. X may depend on only the
        first m <= N tosses (keys of length m), in which case the ratio uses the
        probabilities of the first m tosses. E_0[X] = EX and E_m[X] = X.
        """
        if not x:
            return {}

        m = len(next(iter(x.keys())))
        if any(len(k) != m for k in x):
            raise ValueError("All keys in x must have the same length -- X must be a random variable defined at a single, uniform time.")
        if not (0 <= n <= m <= self.n_periods):
            raise ValueError(f"Time index n={n} must be <= m={m} <= N={self.n_periods}")

        if n == m:
            return dict(x)

        continuations = _sequences(m - n)
        result = {}
        for prefix in _sequences(n):
            weighted = sum(x[prefix + cont] * self._cylinder_probabilities[prefix + cont] for cont in continuations)
            result[prefix] = weighted / self._cylinder_probabilities[prefix]
        return result

    def expectation(self, x: dict[str, float]) -> float:
        """
        Expectation of X, E_0[X] = EX (Definition 6.2.2).
        """
        return self.conditional_expectation(x, 0)[""]

    def radon_nikodym_derivative(self, reference: "CoinTossSpace | PathProbabilitySpace") -> dict[str, float]:
        """
        Radon-Nikodym derivative Z(omega) = P(omega) / P_ref(omega) of this measure
        with respect to a reference measure on the same Omega, for every omega.
        Uses Eq. (3.1.1).
        """
        if reference.n_periods != self.n_periods:
            raise ValueError(f"Both measures must live on the same Omega (N={self.n_periods} vs N={reference.n_periods}).")
        return {w: self.path_probabilities[w] / reference.probability(w) for w in self.get_omega()}

    def change_of_measure(self, z: dict[str, float]) -> "PathProbabilitySpace":
        """
        New measure P_new(omega) = Z(omega) P(omega), i.e. Eq. (3.1.1) solved for the
        new measure, as Definition 6.4.1 (p. 161) does for the m-forward measure.
        Z must be strictly positive with E[Z] = 1 (Theorem 3.1.1(i)-(ii)); the
        constructor rejects any Z that is not.
        """
        return PathProbabilitySpace({w: z[w] * self.path_probabilities[w] for w in self.get_omega()})