class Solution:  # @4 封装本题解法。
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:  # @5
        ans = []  # @6
        path = []  # @7
        for i in range(1, k + 1):  # @8
            path.append(i)  # @9
        more = True  # @11
        while more:  # @12
            sum = 0  # @13
            for x in path:  # @14
                sum += x  # @15
            if sum == n:  # @17
                ans.append(path.copy())  # @18
            pos = k - 1  # @20
            while pos >= 0 and path[pos] == 10 - k + pos:  # @21
                pos -= 1  # @22
            more = pos >= 0  # @24
            if more:  # @25
                path[pos] += 1  # @26
                for i in range(pos + 1, k):  # @27
                    path[i] = path[i - 1] + 1  # @28
        return ans  # @32
# %%
def solve(data, s):
    a = data.range(data.num(),2,9)
    b = data.range(data.num(),1,60)
    return s.combinationSum3(a, b)
