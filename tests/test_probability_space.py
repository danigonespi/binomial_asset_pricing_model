import pytest
import math
from itertools import product
from binomial_pricer.probability_space import CoinTossSpace, PathProbabilitySpace
from binomial_pricer.stochastic_properties import is_martingale

def test_eq_2_1_1_omega_generation():
    """Eq. (2.1.1): Omega for three tosses has the 8 sequences HHH, ..., TTT."""
    space = CoinTossSpace(n_periods=3, p=0.5)
    omega = space.get_omega()
    assert len(omega) == 8
    assert "HHH" in omega
    assert "TTT" in omega

def test_eq_2_1_4_probability_measure_sums_to_one():
    """Definition 2.1.1: Probabilities must sum to 1."""
    space = CoinTossSpace(n_periods=3, p=0.25)
    total_prob = sum(space.probability(w) for w in space.get_omega())
    assert math.isclose(total_prob, 1.0)

def test_eq_2_1_7_event_probability_and_complement():
    """Exercise 2.1: Event subsets and complement property."""
    space = CoinTossSpace(n_periods=2, p=0.4)
    event_A = {"HH", "HT"}  
    
    assert math.isclose(space.event_probability(event_A), 0.4)
    
    event_Ac = set(space.get_omega()) - event_A
    assert math.isclose(space.event_probability(event_Ac), 1.0 - space.event_probability(event_A))

def test_theorem_2_2_5_jensens_inequality():
    """Theorem 2.2.5: E[phi(X)] >= phi(E[X]) for a convex function."""
    space = CoinTossSpace(n_periods=2, p=0.5)
    X = {"HH": 2.0, "HT": -1.0, "TH": 0.0, "TT": 4.0}
    
    phi_X = {w: val**2 for w, val in X.items()}
    
    E_phi_X = space.expectation(phi_X)
    phi_E_X = space.expectation(X) ** 2
    
    assert E_phi_X >= phi_E_X

def test_eq_2_3_7_and_2_3_8_boundary_conditions():
    """Eq (2.3.7): E_0[X] = EX, and Eq (2.3.8): E_N[X] = X"""
    space = CoinTossSpace(n_periods=2, p=0.4)
    X = {"HH": 1.0, "HT": 2.0, "TH": 3.0, "TT": 4.0}
    
    E0_X = space.conditional_expectation(X, 0)
    assert math.isclose(E0_X[""], space.expectation(X))
    
    EN_X = space.conditional_expectation(X, 2)
    assert EN_X == X

def test_theorem_2_3_2_i_linearity():
    """Theorem 2.3.2(i): Linearity of conditional expectations."""
    space = CoinTossSpace(n_periods=2, p=0.4)
    X = {"HH": 1.0, "HT": 2.0, "TH": 3.0, "TT": 4.0}
    Y = {"HH": 5.0, "HT": -1.0, "TH": 0.0, "TT": 2.0}
    c1, c2 = 2.0, -1.5
    
    combo = {w: c1 * X[w] + c2 * Y[w] for w in X}
    E_1_combo = space.conditional_expectation(combo, 1)
    
    E_1_X = space.conditional_expectation(X, 1)
    E_1_Y = space.conditional_expectation(Y, 1)
    
    for w in E_1_combo:
        expected = c1 * E_1_X[w] + c2 * E_1_Y[w]
        assert math.isclose(E_1_combo[w], expected)

def test_theorem_2_3_2_ii_taking_out_what_is_known():
    """Theorem 2.3.2(ii): E_n[XY] = X E_n[Y] if X depends only on the first n tosses."""
    space = CoinTossSpace(n_periods=2, p=0.4)
    X = {"HH": 2.0, "HT": 2.0, "TH": 5.0, "TT": 5.0}  
    Y = {"HH": 1.0, "HT": -1.0, "TH": 3.0, "TT": 4.0}
    
    XY = {w: X[w] * Y[w] for w in space.get_omega()}
    
    E_1_XY = space.conditional_expectation(XY, n=1)
    E_1_Y = space.conditional_expectation(Y, n=1)
    
    for prefix in ["H", "T"]:
        x_val = X[prefix + "H"]  
        assert math.isclose(E_1_XY[prefix], x_val * E_1_Y[prefix])

def test_theorem_2_3_2_iii_iterated_conditioning():
    """Theorem 2.3.2(iii): E_n[E_m[X]] = E_n[X] for n <= m."""
    space = CoinTossSpace(n_periods=3, p=0.4)
    X = {"HHH": 1.0, "HHT": 2.0, "HTH": 3.0, "HTT": 4.0, 
         "THH": 5.0, "THT": 6.0, "TTH": 7.0, "TTT": 8.0}
    
    E_2_X = space.conditional_expectation(X, 2)
    E_1_E_2_X = space.conditional_expectation(E_2_X, 1)
    E_1_X = space.conditional_expectation(X, 1)
    
    for w in E_1_X:
        assert math.isclose(E_1_E_2_X[w], E_1_X[w])

def test_theorem_2_3_2_iv_independence():
    """Theorem 2.3.2(iv): E_n[X] = EX if X depends only on tosses n+1 to N."""
    space = CoinTossSpace(n_periods=2, p=0.6)
    X = {"HH": 5.0, "HT": -2.0, "TH": 5.0, "TT": -2.0}
    
    E_1_X = space.conditional_expectation(X, 1)
    EX = space.expectation(X)
    
    for w in E_1_X:
        assert math.isclose(E_1_X[w], EX)

def test_theorem_2_3_2_v_conditional_jensen():
    """Theorem 2.3.2(v): Conditional Jensen's inequality E_n[phi(X)] >= phi(E_n[X])."""
    space = CoinTossSpace(n_periods=2, p=0.5)
    X = {"HH": 2.0, "HT": -1.0, "TH": 0.0, "TT": 4.0}
    
    phi_X = {w: val**2 for w, val in X.items()}
    
    E_1_phi_X = space.conditional_expectation(phi_X, 1)
    E_1_X = space.conditional_expectation(X, 1)

    for w in E_1_X:
        assert E_1_phi_X[w] >= E_1_X[w]**2 - 1e-9


# --- PathProbabilitySpace: measures with nonindependent coin tosses (Section 6.2) ---

# Risk-neutral path probabilities of Example 6.2.1 (p. 146), under which the tosses are not independent.
EXAMPLE_6_2_1 = {"HHH": 2/9, "HHT": 1/9, "HTH": 1/12, "HTT": 1/12,
                 "THH": 1/6, "THT": 1/12, "TTH": 1/8, "TTT": 1/8}

X3 = {"HHH": 1.0, "HHT": -2.0, "HTH": 3.5, "HTT": 0.0, "THH": 4.0, "THT": -1.0, "TTH": 2.5, "TTT": 6.0}
Y3 = {"HHH": 0.5, "HHT": 2.0, "HTH": -1.0, "HTT": 3.0, "THH": 1.5, "THT": 0.0, "TTH": -2.0, "TTT": 1.0}


@pytest.fixture
def dependent_space():
    return PathProbabilitySpace(EXAMPLE_6_2_1)


class TestPathProbabilitySpaceValidation:
    def test_rejects_non_positive_path_probability(self):
        """Definition 6.2.2 requires every sequence to have strictly positive probability."""
        probs = dict(EXAMPLE_6_2_1, HHH=0.0, HHT=1/3)
        with pytest.raises(ValueError, match="strictly positive"):
            PathProbabilitySpace(probs)

    def test_rejects_probabilities_not_summing_to_one(self):
        """Definition 2.1.1: the probabilities of all outcomes sum to one."""
        with pytest.raises(ValueError, match="sum to 1"):
            PathProbabilitySpace(dict(EXAMPLE_6_2_1, TTT=0.5))

    def test_rejects_missing_sequence(self):
        """The measure must assign a probability to every sequence of N tosses."""
        probs = {w: p for w, p in EXAMPLE_6_2_1.items() if w != "TTT"}
        with pytest.raises(ValueError, match="missing"):
            PathProbabilitySpace(probs)

    def test_rejects_sequences_of_different_lengths(self):
        """All outcomes in Omega have the same length N."""
        with pytest.raises(ValueError, match="same length"):
            PathProbabilitySpace({"H": 0.5, "TT": 0.5})

    def test_rejects_empty_measure(self):
        """An empty measure is rejected."""
        with pytest.raises(ValueError):
            PathProbabilitySpace({})

    def test_transition_probabilities_must_lie_in_open_unit_interval(self):
        """Every path must have positive probability (Definition 6.2.2), so transition probabilities lie in (0, 1)."""
        with pytest.raises(ValueError, match=r"\(0, 1\)"):
            PathProbabilitySpace.from_transition_probabilities({"": 1.0, "H": 0.5, "T": 0.5})

    def test_transition_probabilities_must_cover_every_node(self):
        """A transition probability is needed at every node of the tree."""
        with pytest.raises(ValueError, match="missing"):
            PathProbabilitySpace.from_transition_probabilities({"": 0.5, "H": 0.5})

    def test_measure_cannot_be_mutated_from_outside(self):
        """The constructor copies the dictionary, so later changes to the input do not leak in."""
        probs = dict(EXAMPLE_6_2_1)
        space = PathProbabilitySpace(probs)
        probs["HHH"] = 0.9
        assert space.probability("HHH") == pytest.approx(2/9)


class TestPathProbabilitySpaceConstruction:
    def test_independent_tosses_reproduce_definition_2_3_1(self):
        """With independent tosses, Definition 6.2.2 must reduce to Definition 2.3.1 (Remark 6.2.3)."""
        coin_space = CoinTossSpace(n_periods=3, p=0.3)
        general = PathProbabilitySpace.from_coin_toss_space(coin_space)
        for n in range(4):
            expected = coin_space.conditional_expectation(X3, n)
            computed = general.conditional_expectation(X3, n)
            for prefix in expected:
                assert computed[prefix] == pytest.approx(expected[prefix])

    def test_transition_probabilities_rebuild_example_6_2_1(self):
        """Multiplying the transition probabilities along the links of Figure 6.2.1 recovers the path probabilities."""
        p_heads = {"": 1/2, "H": 2/3, "T": 1/2, "HH": 2/3, "HT": 1/2, "TH": 2/3, "TT": 1/2}
        rebuilt = PathProbabilitySpace.from_transition_probabilities(p_heads)
        for w, prob in EXAMPLE_6_2_1.items():
            assert rebuilt.probability(w) == pytest.approx(prob)

    def test_prefix_probability_equals_probability_of_the_event(self, dependent_space):
        """P{omega_1 omega_2 = HT} is the probability of the event {HTH, HTT} (Eq. 2.1.5)."""
        assert dependent_space.probability("HT") == pytest.approx(dependent_space.event_probability({"HTH", "HTT"}))
        assert dependent_space.probability("") == pytest.approx(1.0)

    def test_transition_probabilities_leaving_each_node_sum_to_one(self, dependent_space):
        """Example 6.2.1: the two links leaving each node carry probabilities that add up to one."""
        for n in range(3):
            for prefix in ["".join(s) for s in product("HT", repeat=n)]:
                total = dependent_space.transition_probability(prefix, "H") + dependent_space.transition_probability(prefix, "T")
                assert total == pytest.approx(1.0)

    def test_degenerate_zero_period_space(self):
        """N = 0: Omega holds the single empty sequence and EX = X."""
        space = PathProbabilitySpace({"": 1.0})
        assert space.n_periods == 0
        assert space.get_omega() == [""]
        assert space.expectation({"": 7.0}) == pytest.approx(7.0)


class TestExercise6_1:
    """
    Exercise 6.1: the properties of Theorem 2.3.2 when conditional expectation is defined by
    Definition 6.2.2, checked on the nonindependent measure of Example 6.2.1.
    """

    def test_boundary_conditions(self, dependent_space):
        """Definition 6.2.2: E_0[X] = EX and E_N[X] = X."""
        assert dependent_space.conditional_expectation(X3, 0)[""] == pytest.approx(dependent_space.expectation(X3))
        assert dependent_space.conditional_expectation(X3, 3) == X3

    def test_i_linearity(self, dependent_space):
        """Theorem 2.3.2(i) under Definition 6.2.2: E_n[c_1 X + c_2 Y] = c_1 E_n[X] + c_2 E_n[Y]."""
        c1, c2 = 2.0, -1.5
        combo = {w: c1 * X3[w] + c2 * Y3[w] for w in X3}
        for n in range(4):
            lhs = dependent_space.conditional_expectation(combo, n)
            e_x = dependent_space.conditional_expectation(X3, n)
            e_y = dependent_space.conditional_expectation(Y3, n)
            for prefix in lhs:
                assert lhs[prefix] == pytest.approx(c1 * e_x[prefix] + c2 * e_y[prefix])

    def test_ii_taking_out_what_is_known(self, dependent_space):
        """E_2[XY] = X E_2[Y] when X depends only on the first two tosses."""
        x_known = {w: {"HH": 2.0, "HT": -1.0, "TH": 5.0, "TT": 0.5}[w[:2]] for w in X3}
        xy = {w: x_known[w] * Y3[w] for w in X3}
        lhs = dependent_space.conditional_expectation(xy, 2)
        e_y = dependent_space.conditional_expectation(Y3, 2)
        for prefix in lhs:
            assert lhs[prefix] == pytest.approx(x_known[prefix + "H"] * e_y[prefix])

    def test_iii_iterated_conditioning(self, dependent_space):
        """E_n[E_m[X]] = E_n[X] for n <= m, in particular E[E_m[X]] = EX."""
        for m in range(4):
            e_m = dependent_space.conditional_expectation(X3, m)
            for n in range(m + 1):
                lhs = dependent_space.conditional_expectation(e_m, n)
                rhs = dependent_space.conditional_expectation(X3, n)
                for prefix in rhs:
                    assert lhs[prefix] == pytest.approx(rhs[prefix])

    def test_iv_independence_fails_when_tosses_are_dependent(self, dependent_space):
        """
        Theorem 2.3.2(iv) does not carry over: X = 1{omega_3 = H} depends only on the third toss,
        yet E_2[X] is not constant, because the third toss is not independent of the first two.
        E_2[X](HH) = 2/3, E_2[X](HT) = 1/2 and EX = 2/9 + 1/12 + 1/6 + 1/8 = 43/72.
        (Our reading: Remark 6.2.3 says Definition 6.2.2 satisfies all the properties of Theorem 2.3.2.)
        """
        x = {w: 1.0 if w[2] == "H" else 0.0 for w in X3}
        e_2 = dependent_space.conditional_expectation(x, 2)
        assert e_2["HH"] == pytest.approx(2/3)
        assert e_2["HT"] == pytest.approx(1/2)
        assert dependent_space.expectation(x) == pytest.approx(43/72)
        assert e_2["HH"] != pytest.approx(dependent_space.expectation(x))

    def test_iv_independence_holds_for_independent_tosses(self):
        """When the measure does make the tosses independent, property (iv) holds again."""
        space = PathProbabilitySpace.from_coin_toss_space(CoinTossSpace(n_periods=3, p=0.35))
        x = {w: {"H": 4.0, "T": -1.0}[w[2]] for w in X3}
        e_2 = space.conditional_expectation(x, 2)
        for prefix in e_2:
            assert e_2[prefix] == pytest.approx(space.expectation(x))

    def test_v_conditional_jensen(self, dependent_space):
        """Theorem 2.3.2(v) under Definition 6.2.2, with phi(x) = x^2: E_n[X^2] >= (E_n[X])^2."""
        phi_x = {w: val ** 2 for w, val in X3.items()}
        for n in range(4):
            e_phi = dependent_space.conditional_expectation(phi_x, n)
            e_x = dependent_space.conditional_expectation(X3, n)
            for prefix in e_x:
                assert e_phi[prefix] >= e_x[prefix] ** 2 - 1e-12


class TestCompatibilityWithEarlierChapters:
    def test_is_martingale_accepts_the_general_measure(self, dependent_space):
        """By iterated conditioning, M_n = E_n[X] is a martingale under the measure that defines it."""
        process = [dependent_space.conditional_expectation(X3, n) for n in range(4)]
        assert is_martingale(dependent_space, process)

    def test_martingale_under_independent_tosses_is_not_one_here(self, dependent_space):
        """The same construction under p = 1/2 is a martingale for CoinTossSpace, not for Example 6.2.1."""
        coin_space = CoinTossSpace(n_periods=3, p=0.5)
        process = [coin_space.conditional_expectation(X3, n) for n in range(4)]
        assert is_martingale(coin_space, process)
        assert not is_martingale(dependent_space, process)

    def test_change_of_measure_lemmas_3_2_5_and_3_2_6(self, dependent_space):
        """
        For P_new = Z P: E_new[Y] = E[ZY] (Lemma 3.2.5) and E_new_n[Y] = E_n[ZY] / Z_n with
        Z_n = E_n[Z] (Lemma 3.2.6), with Example 6.2.1 as the reference measure.
        """
        raw = {w: 1.0 + 0.1 * i for i, w in enumerate(dependent_space.get_omega())}
        mean = dependent_space.expectation(raw)
        z = {w: v / mean for w, v in raw.items()}
        new_space = dependent_space.change_of_measure(z)

        zy = {w: z[w] * Y3[w] for w in z}
        assert new_space.expectation(Y3) == pytest.approx(dependent_space.expectation(zy))
        for n in range(4):
            z_n = dependent_space.conditional_expectation(z, n)
            e_zy = dependent_space.conditional_expectation(zy, n)
            e_new = new_space.conditional_expectation(Y3, n)
            for prefix in e_new:
                assert e_new[prefix] == pytest.approx(e_zy[prefix] / z_n[prefix])

    def test_radon_nikodym_derivative_inverts_change_of_measure(self, dependent_space):
        """Eq. (3.1.1): the derivative of P_new = Z P with respect to P is Z itself."""
        coin_space = CoinTossSpace(n_periods=3, p=0.6)
        z = dependent_space.radon_nikodym_derivative(coin_space)
        rebuilt = PathProbabilitySpace.from_coin_toss_space(coin_space).change_of_measure(z)
        for w in EXAMPLE_6_2_1:
            assert rebuilt.probability(w) == pytest.approx(EXAMPLE_6_2_1[w])

    def test_change_of_measure_rejects_z_without_unit_expectation(self, dependent_space):
        """Theorem 3.1.1(ii): a Radon-Nikodym derivative must have expectation one."""
        with pytest.raises(ValueError, match="sum to 1"):
            dependent_space.change_of_measure({w: 2.0 for w in EXAMPLE_6_2_1})