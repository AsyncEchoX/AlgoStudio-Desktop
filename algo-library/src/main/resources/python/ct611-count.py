class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def totalFruit(self, fruits: list[int]) -> int:  # @5
        freq = {}  # @6
        left = 0  # @7
        best = 0  # @8
        for right in range(len(fruits)):  # @9
            ch = fruits[right]  # @10
            freq[ch] = freq.get(ch, 0) + 1  # @11
            while len(freq) > 2:  # @12
                drop = fruits[left]  # @13
                freq[drop] -= 1  # @14
                if freq[drop] == 0:  # @15
                    freq.pop(drop, None)  # @16
                left += 1  # @18
            best = max(best, right - left + 1)  # @20
        return best  # @22
# %%
def solve(data,s):
    a=data.ints()
    data.check(len(a)<=60,"至多 60 项。")
    for x in a:
        data.range(x,0,100000)
    return s.totalFruit(a)
