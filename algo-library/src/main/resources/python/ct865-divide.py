class Solution:  # @4 封装本题解法。
    def minNumberOperations(self, target: list[int]) -> int:  # @5
        n = len(target)  # @6
        total = 0  # @7
        stack = []  # @8
        stack.append((0, n, 0))  # @9
        while stack:  # @10
            task = stack.pop()  # @11
            l = task[0]  # @12
            r = task[1]  # @13
            p = l  # @14
            for j in range(l + 1, r):  # @15
                if target[j] < target[p]:  # @16
                    p = j  # @17
            add = target[p] - task[2]  # @20
            total += add  # @21
            if l < p:  # @22
                stack.append((l, p, target[p]))  # @23
            if p + 1 < r:  # @25
                stack.append((p + 1, r, target[p]))  # @26
        return total  # @29
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,100000)
    return s.minNumberOperations(a)
