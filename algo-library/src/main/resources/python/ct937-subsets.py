class Solution:  # @4 封装本题解法。
    def largestDivisibleSubset(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        a = nums.copy()  # @7
        a.sort()  # @8
        limit = 1 << n  # @9
        best = 0  # @10
        chosen = 0  # @11
        for mask in range(1, limit):  # @12
            size = mask.bit_count()  # @13
            if size > best:  # @14
                valid = True  # @15
                for i in range(0, n):  # @16
                    if (mask & (1 << i)) != 0:  # @17
                        for j in range(i + 1, n):  # @18
                            if (mask & (1 << j)) != 0 and a[j] % a[i] != 0:  # @19
                                valid = False  # @20
                                break  # @21
                    if not valid:  # @25
                        break  # @26
                if valid:  # @29
                    chosen = mask  # @30
                    best = size  # @31
        answer = [0] * (best)  # @35
        pos = 0  # @36
        for i in range(0, n):  # @37
            if (chosen & (1 << i)) != 0:  # @38
                answer[pos] = a[i]  # @39
                pos += 1  # @40
        return answer  # @43
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,12)
    for z in a:
        data.range(z,1,2000000000)
    data.check(len(set(a))==len(a),"元素不能重复。")
    return s.largestDivisibleSubset(a)
