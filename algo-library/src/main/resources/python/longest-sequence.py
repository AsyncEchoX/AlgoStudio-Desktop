class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestConsecutive(self, a: list[int]) -> int:  # @5
        seen = {}  # @6 用字典的键去重，按首次插入的顺序遍历。
        for v in a:  # @7
            seen[v] = None  # @8 只用字典的键去重，按首次出现的顺序遍历。
        best = 0  # @10
        for x in seen:  # @11
            if x - 1 in seen:  # @12
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            end = x  # @13
            while end in seen:  # @14
                end += 1  # @15
            best = max(best, (end - x))  # @17
        return best  # @19
# %%
def solve(data, s):
    return s.longestConsecutive(data.ints())
