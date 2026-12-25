import itertools
from collections.abc import Iterator

class RecombiningLattice:
    """
    Purely combinatorial description of an N-period binomial tree: the nodes
    of the recombined lattice and the 2^N sequences of tosses.
    """
    def __init__(self, n_periods: int) -> None:
        self.n_periods = n_periods

    def num_nodes(self, step: int) -> int:
        """
        In a standard recombining binomial tree, the number of nodes
        at step n is n + 1.

        Kept as a pure combinatorial structure utility. Chapter 6 uses it
        in head_count_security_prices (Exercise 6.7), where the n + 1 nodes
        at time n index the number of heads k, regardless of the interest
        rate process that traverses the tree.
        """
        return step + 1

    def enumerate_paths(self) -> Iterator[str]:
        """
        Generates the 2^n_periods sequences 'HHH...', 'HHT...', etc.
        It is the actual calculation mechanism of this batch since, not yet having
        the state reduction of Section 1.3, the engine traverses
        these complete sequences.
        """
        if self.n_periods == 0:
            yield ""
            return
        
        for p in itertools.product("HT", repeat=self.n_periods):
            yield "".join(p)