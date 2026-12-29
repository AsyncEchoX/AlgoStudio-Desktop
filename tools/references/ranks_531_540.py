"""Independent checks for CodeTop ranks 531–540."""


def ranks_531_532_539_540(check):
    from itertools import product, permutations

    def queries():
        # Replay each equally likely ticket once, then repeat in reverse.
        for n in range(1, 7):
            for a in product(range(3), repeat=n):
                for x in sorted(set(a)):
                    choices = list(range(a.count(x)))
                    draws = choices + choices[::-1]
                    yield list(a), [x] * len(draws), draws

    check(531, queries(), "pickMany",
          lambda a, targets, draws: [[i for i, value in enumerate(a) if value == t][d]
                                     for t, d in zip(targets, draws)])

    def fizz(n):
        return " ".join(("fizz" if i % 3 == 0 else "") + ("buzz" if i % 5 == 0 else "")
                        or str(i) for i in range(1, n+1))

    check(532, ((n,) for n in range(1, 33) for _ in range(3)), "fizzBuzz", fizz)
    check(539, ((n,) for n in range(1, 17) for _ in range(5)), "fooBar", lambda n: "foobar" * n)

    def smallest(words):
        for order in permutations(sorted(set("".join(words)))):
            if words == sorted(words, key=lambda w: tuple(map(order.index, w))):
                return "".join(order)
        return ""

    check(540, ((list(words),) for n in range(1, 5)
                for words in product(("a", "b", "c", "aa", "ab", "ac", "bb", "ca"), repeat=n)),
          "alienOrder", smallest)


def ranks_533_536_538(check):
    from .support import trees, paths
    from .ranks_051_100 import calculations

    def difference(t):
        p = paths(t)
        return max((abs(v - p[k[:i]]) for k, v in p.items() for i in range(len(k))), default=0)

    def vertical(t):
        data = paths(t)
        groups = {}
        for path, value in data.items():
            groups.setdefault(path.count("R") - path.count("L"), []).append((len(path),value))
        return [[v for _, v in sorted(groups[c])] for c in sorted(groups)]

    check(533, ((t,) for t in trees(4, alphabet=[0, 1, 100000])), "maxAncestorDiff", difference)
    check(536, ((t,) for t in trees(5, alphabet=[1, 2])), "verticalTraversal", vertical)
    check(538, calculations(), "calculate", lambda s, y: y, arguments=lambda t:t[:1])


def ranks_534_535_537(check):
    from functools import lru_cache
    from .support import words


    @lru_cache(None)
    def nim_winner(n):
        return any(not nim_winner(n - move) for move in range(1, min(n, 3) + 1))


    def runs_total(n):
        count = 0
        for first in range(1, n + 1):
            total = 0
            for x in range(first, n + 1):
                total += x
                if total >= n:
                    count += total == n
                    break
        return count

    check(534, ((n,) for n in range(1, 121)), "canWinNim", nim_winner)
    check(535, ((s,) for s in words("aZ ", 7) if s.strip()), "lengthOfLastWord",
          lambda s: len(s.split()[-1]))
    check(537, ((n,) for n in range(1, 501)), "consecutiveNumbersSum", runs_total)


def cases(check):
    ranks_531_532_539_540(check)
    ranks_533_536_538(check)
    ranks_534_535_537(check)
