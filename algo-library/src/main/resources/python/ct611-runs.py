class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def totalFruit(self, fruits: list[int]) -> int:  # @5
        if len(fruits) == 0:  # @6
            return 0  # @7
        last = fruits[0]  # @9
        other = last  # @10
        run = 0  # @11
        size = 0  # @12
        best = 0  # @13
        for ch in fruits:  # @14
            if ch == last or ch == other:  # @15
                size += 1  # @16
            else:  # @17
                size = run + 1  # @18
            if ch == last:  # @20
                run += 1  # @21
            else:  # @22
                other = last  # @23
                last = ch  # @24
                run = 1  # @25
            best = max(best, size)  # @27
        return best  # @29
# %%
def solve(data,s):
    a=data.ints()
    data.check(len(a)<=60,"至多 60 项。")
    for x in a:
        data.range(x,0,100000)
    return s.totalFruit(a)
