from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def equationsPossible(self, equations: list[str]) -> bool:  # @5
        n = len(equations)  # @6
        link = [[0] * (26) for _ in range(26)]  # @7
        for phase in range(0, 2):  # @8
            for i in range(0, n):  # @9
                e = equations[i]  # @10
                equal = e[1] == '='  # @11
                if equal == (phase == 0):  # @12
                    a = ord(e[0]) - ord('a')  # @13
                    b = ord(e[3]) - ord('a')  # @14
                    if equal:  # @15
                        link[a][b] = 1  # @16
                        link[b][a] = 1  # @17
                    else:  # @19
                        seen = [0] * (26)  # @20
                        seen[a] = 1  # @21
                        q = deque()  # @22
                        q.append(a)  # @23
                        while q:  # @24
                            u = q.popleft()  # @25
                            for v in range(0, 26):  # @26
                                if link[u][v] == 1 and seen[v] == 0:  # @27
                                    seen[v] = 1  # @28
                                    q.append(v)  # @29
                        if seen[b] == 1:  # @33
                            return False  # @34
        return True  # @40
# %%
def solve(data, s):
    a=data.words()
    data.check(len(a) >= 1 and len(a) <= 18,"约束条数无效。")
    for s0 in a:data.check(re.fullmatch("[a-z][!=]=[a-z]",s0),"约束格式不正确。")
    return s.equationsPossible(a)
