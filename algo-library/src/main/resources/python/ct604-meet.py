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
        if initial == "123450":  # @22
            return 0  # @23
        front = [initial]  # @25
        back = ["123450"]  # @26
        seen = {initial, "123450"}  # @27
        steps = 0  # @28
        while front and back:  # @29
            steps += 1  # @30
            layer = []  # @31
            target = set(back)  # @32
            for state in front:  # @33
                hole = state.index('0')  # @34
                for p in next[hole]:  # @35
                    a = list(state)  # @36
                    a[hole] = a[p]  # @37
                    a[p] = '0'  # @38
                    child = "".join(a)  # @39
                    if child in target:  # @40
                        return steps  # @41
                    if child not in seen:  # @43
                        seen.add(child)  # @44
                        layer.append(child)  # @45
            front = back  # @49
            back = layer  # @50
        return -1  # @52
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 3 and len(a[0]) <= 3, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 5)
    data.check(len(a)==2 and len(a[0])==3 and len({x for row in a for x in row})==6, "需要六个不同数字。")
    return s.slidingPuzzle(a)
