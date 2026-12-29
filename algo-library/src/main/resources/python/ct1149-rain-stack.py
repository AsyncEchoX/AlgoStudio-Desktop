from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def trap(self, h: list[int]) -> int:  # @5
        st = deque()  # @6
        water = 0  # @7 累加已由左右边界封闭的水量。
        for r in range(len(h)):  # @8
            while st and h[r] > h[st[-1]]:  # @9
                bottom = st.pop()  # @10
                if not st:  # @11
                    break  # @- 结束当前循环，转到循环之后。
                l = st[-1]  # @12
                height = min(h[l], h[r]) - h[bottom]  # @13
                water += height * (r - l - 1)  # @14
            st.append(r)  # @16
        return water  # @18
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.check(x >= 0, '高度不能为负')
    return s.trap(a)
