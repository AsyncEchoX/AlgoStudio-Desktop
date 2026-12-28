class Solution:  # @4 把解法和辅助方法放在同一类中。
    MOD = 1000000007  # @5
    BASE = 131  # @6

    def findLength(self, a: list[int], b: list[int]) -> int:  # @7
        m, n = len(a), len(b)  # @8
        best = 0  # @9
        pa = [0] * (m + 1)  # @10
        pb = [0] * (n + 1)  # @11
        power = [0] * (min(m, n) + 1)  # @12
        power[0] = 1  # @13
        for i in range(m):  # @14
            pa[i + 1] = (pa[i] * self.BASE + a[i]) % self.MOD  # @15
        for i in range(n):  # @17
            pb[i + 1] = (pb[i] * self.BASE + b[i]) % self.MOD  # @18
        for i in range(1, len(power)):  # @20
            power[i] = power[i - 1] * self.BASE % self.MOD  # @21
        lo, hi = 1, min(m, n)  # @23
        while lo <= hi:  # @24
            k = lo + (hi - lo) // 2  # @25
            positions = {}  # @26
            i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
            while i + k <= m:  # @27
                key = (pa[i + k] - pa[i] * power[k] % self.MOD + self.MOD) % self.MOD  # @28
                positions.setdefault(key, []).append(i)  # @29
                i += 1  # @- 更新 i，供下一步使用。
            found = False  # @31
            j = 0  # @- 内层扫描从第一个位置重新开始。
            while j + k <= n and not found:  # @32
                key = (pb[j + k] - pb[j] * power[k] % self.MOD + self.MOD) % self.MOD  # @33
                if key not in positions:  # @34
                    j += 1  # @- 更新 j，供下一步使用。
                    continue  # @35
                for i in positions.get(key):  # @37
                    z = 0  # @38
                    while z < k and a[i + z] == b[j + z]:  # @39
                        z += 1  # @40
                    if z == k:  # @42
                        found = True  # @43
                        break  # @44
                j += 1  # @- 更新 j，供下一步使用。
            if found:  # @48
                best = k  # @49
                lo = k + 1  # @50
            else:  # @51
                hi = k - 1  # @52
        return best  # @55
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    for x in [a, b]:
        data.check(len(x) <= 64, '每行最多 64 项')
        for v in x:
            data.range(v, 0, 100)
    return s.findLength(a, b)
