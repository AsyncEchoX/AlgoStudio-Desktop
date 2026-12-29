class Solution:  # @4 封装本题解法。
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:  # @5
        m = len(primes)  # @6
        import heapq; heap = []  # @7
        seen = set()  # @8
        heapq.heappush(heap,1)  # @9
        seen.add(1)  # @10
        for rank in range(1, n + 1):  # @11
            if not heap:  # @12
                return -1  # @13
            x = heapq.heappop(heap)  # @15
            if rank == n:  # @16
                return x  # @17
            for i in range(0, m):  # @19
                product = x * primes[i]  # @20
                if product <= 2147483647:  # @21
                    v = product  # @22
                    if v not in seen:  # @23
                        seen.add(v)  # @24
                        heapq.heappush(heap,v)  # @25
        return -1  # @30
# %%
def solve(data, s):
    n = data.range(data.num(),1,40)
    a = data.ints()
    data.range(len(a),1,10)
    last = 1
    for x in a:
        data.range(x,last+1,97)
        data.check(all(x%p for p in range(2,x) if p*p<=x),"需要质数。")
        last = x
    v = s.nthSuperUglyNumber(n,a)
    data.check(v>0,"答案超出 32 位整数范围。")
    return v
