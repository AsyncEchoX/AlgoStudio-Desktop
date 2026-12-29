from collections import deque  # @- 队列按发现顺序展开棋盘。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def slidingPuzzle(self, board: list[list[int]]) -> int:  # @5
        initial = ""  # @6
        for k in range(0, 6):  # @7
            initial += str(board[k // 3][k % 3])  # @8
        inv = 0  # @10
        for i in range(1, 6):  # @11
            for j in range(0, i):  # @12
                if initial[i] != '0' and initial[j] > initial[i]:  # @13
                    inv += 1  # @14
        if inv % 2 != 0:  # @18
            return -1  # @19
        next = [[1,3],[0,2,4],[1,5],[0,4],[1,3,5],[2,4]]  # @21
        q = deque([initial])  # @22
        dist = {}  # @23
        dist[initial] = 0  # @24
        while q:  # @25
            state = q.popleft()  # @26
            steps = dist[state]  # @27
            if state == "123450":  # @28
                return steps  # @29
            hole = state.index('0')  # @31
            for p in next[hole]:  # @32
                a = list(state)  # @33
                a[hole] = a[p]  # @34
                a[p] = '0'  # @35
                child = "".join(a)  # @36
                if child not in dist:  # @37
                    dist[child] = steps+1  # @38
                    q.append(child)  # @39
        return -1  # @43
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 3 and len(a[0]) <= 3, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 5)
    data.check(len(a)==2 and len(a[0])==3 and len({x for row in a for x in row})==6, "需要六个不同数字。")
    return s.slidingPuzzle(a)
