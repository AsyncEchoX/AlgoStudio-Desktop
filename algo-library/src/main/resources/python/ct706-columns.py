class Solution:  # @4 封装本题解法。
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:  # @5
        m = len(primes)  # @6
        seq = [0] * (n)  # @7
        seq[0] = 1  # @8
        idx = [0] * (m)  # @9
        values = [0] * (m)  # @10
        for i in range(1, n):  # @11
            next = 2147483648  # @12
            for j in range(0, m):  # @13
                values[j] = primes[j] * seq[idx[j]]  # @14
                next = min(next, values[j])  # @15
            if next > 2147483647:  # @17
                return -1  # @18
            seq[i] = next  # @20
            for j in range(0, m):  # @21
                if values[j] == next:  # @22
                    idx[j] += 1  # @23
        return seq[n - 1]  # @27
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
