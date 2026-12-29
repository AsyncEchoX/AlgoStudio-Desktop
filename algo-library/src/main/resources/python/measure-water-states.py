from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def canMeasureWater(self, a: int, b: int, target: int) -> bool:  # @5
        queue = deque()  # @6
        queue.append([0, 0])  # @7
        seen = set()  # @8
        seen.add(0)  # @9
        while len(queue) > 0:  # @10
            cur = queue[0]  # @11
            queue.popleft()  # @12
            x = cur[0]  # @13
            y = cur[1]  # @14
            if x + y == target:  # @15
                return True  # @16
            toB = min(x, b - y)  # @18
            toA = min(y, a - x)  # @19
            first = [0, a, x, x, x - toB, x + toA]  # @20
            second = [y, y, 0, b, y + toB, y - toA]  # @21
            for i in range(6):  # @22
                code = first[i] * (b + 1) + second[i]  # @23
                if code not in seen:  # @24
                    seen.add(code)  # @25
                    queue.append([first[i], second[i]])  # @26
        return False  # @30
# %%
def solve(data, s):
    a = data.num()
    b = data.num()
    target = data.num()
    data.check(1 <= a and a <= 24, "a 取值为 1 至 24。")
    data.check(1 <= b and b <= 24, "b 取值为 1 至 24。")
    data.check(0 <= target and target <= 100, "target 取值为 0 至 100。")
    return s.canMeasureWater(a, b, target)
