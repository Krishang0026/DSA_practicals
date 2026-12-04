"""
common.py -- GIVEN. It is in your editor so that you can read it; this file is
the one place that says what P, the hashers and DictionaryBase actually do, so
read it before you start writing. Do not modify it. Both Run and Evaluate
replace whatever you leave here with the original before they import anything,
so an edit changes nothing at all -- not the public tests, not your marks.

What your dictionaries use
  P                  the prime 2**31 - 1; every key k satisfies 0 <= k < P
  ModHasher          index(k, m) = k % m                        (Section 3)
  UniversalHasher    index(k, m) = ((a*k + b) % P) % m          (Section 3)
  DictionaryBase     the base class of both your dictionaries
  TOMBSTONE          the marker linear probing leaves in a deleted slot
  TableFullError     raised when a new key finds no free slot

Behind the scenes -- experiments.py uses these, your dictionaries never do
  SEED               the lab seed S, the same for everyone
  universal_params   the pair (a, b) that UniversalHasher(seed) hashes with
  SplitMix64         a small portable random generator; the same seed gives the
  derive_seed        same numbers on every machine, which is why everyone's
                     analysis answers come out identical
"""

import hashlib

MASK64 = (1 << 64) - 1
P = (1 << 31) - 1            # the prime 2147483647; every key k satisfies 0 <= k < P
SEED = 1101                  # the lab seed S used by the analysis; same for everyone


# --------------------------------------------------------------------------- RNG
class SplitMix64:
    """Deterministic 64-bit generator (Steele, Lea and Flood, 2014)."""

    def __init__(self, seed):
        self.state = seed & MASK64

    def next(self):
        self.state = (self.state + 0x9E3779B97F4A7C15) & MASK64
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        return z ^ (z >> 31)

    def below(self, n):
        """A number in range(n)."""
        return self.next() % n


def derive_seed(seed, label):
    """An independent sub-seed for a named purpose, e.g. derive_seed(s, 'Q1:random')."""
    digest = hashlib.sha256(f"{seed}:{label}".encode()).digest()
    return int.from_bytes(digest[:8], "big")


def universal_params(seed):
    """The pair (a, b) of the universal hash function for this seed,
    with 1 <= a < P and 0 <= b < P."""
    rng = SplitMix64(derive_seed(seed, "universal"))
    a = 1 + rng.below(P - 1)
    b = rng.below(P)
    return (a, b)


# ----------------------------------------------------------------- Hash functions
# A hash function turns a key k into one of the positions 0, 1, ..., m - 1 of a
# table of size m: index(k, m) always returns an integer from 0 to m - 1. Both
# classes are complete -- your dictionaries call index(k, m) and never look
# inside -- and the seed always comes from outside, so every run is reproducible.
class ModHasher:
    """index(k, m) = k % m. Fixed: it makes no choices, so for every m there are
    sets of keys it sends entirely to one position."""

    def index(self, k, m):
        return k % m


class UniversalHasher:
    """index(k, m) = ((a * k + b) % P) % m, for the pair (a, b) that
    universal_params(seed) picks at random. Keeps the seed in self.seed."""

    def __init__(self, seed):
        self.seed = seed
        self.a, self.b = universal_params(seed)

    def index(self, k, m):
        return ((self.a * k + self.b) % P) % m


# -------------------------------------------------------------------- Exceptions
class TableFullError(Exception):
    """Linear probing: a new key finds no free slot (the walk examined every slot)."""


class _Tombstone:
    def __repr__(self):
        return "TOMBSTONE"


TOMBSTONE = _Tombstone()      # linear probing marks deleted slots with this object


# ---------------------------------------------------------------- DictionaryBase
STAT_NAMES = ("probes", "resizes", "moves")


class DictionaryBase:
    """
    The base class of every dictionary in this lab. You write get, set and
    delete; your own file defines __len__, which returns self.size.

      get(key)        -> value; raises KeyError if key is absent
      set(key, value) -> None;  inserts key, or overwrites its value if present
      delete(key)     -> None;  raises KeyError if key is absent

    Given those three, the dunder methods below let a dictionary be used with
    Python's own syntax: m[k], m[k] = v, del m[k] and k in m. Nothing in this
    lab needs them -- they are here to show that the ADT's three operations are
    enough to build the rest.

    __init__ creates self.stats, the counters the problem statement defines.
    Your constructor already calls it, as super().__init__().

    KIND names which dictionary this is ("chaining" or "linear"). Your file
    already sets it, and the checker reads it to find your internal state;
    you never touch it.
    """

    KIND = None

    def __init__(self):
        self.stats = {name: 0 for name in STAT_NAMES}

    def get(self, key):
        raise NotImplementedError

    def set(self, key, value):
        raise NotImplementedError

    def delete(self, key):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def __getitem__(self, key):
        return self.get(key)

    def __setitem__(self, key, value):
        self.set(key, value)

    def __delitem__(self, key):
        self.delete(key)

    def __contains__(self, key):
        try:
            self.get(key)
            return True
        except KeyError:
            return False
