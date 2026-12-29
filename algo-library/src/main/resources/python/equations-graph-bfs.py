from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def calcEquation(self, edges: list[str], ratios: list[float], queries: list[str]) -> list[float]:  # @5
        ids = {}  # @6
        for name in edges:  # @7
            if name not in ids:  # @8
                ids[name] = len(ids)  # @9
        n = len(ids)  # @12
        graph = [[0.0] * n for _ in range(n)]  # @13
        for i in range(len(ratios)):  # @14
            a = ids[edges[2 * i]]  # @15
            b = ids[edges[2 * i + 1]]  # @16
            graph[a][b] = ratios[i]  # @17
            graph[b][a] = 1.0 / ratios[i]  # @18
        result = [0.0] * (len(queries) // 2)  # @20
        for i in range(len(result)):  # @21
            first = queries[2 * i]  # @22
            second = queries[2 * i + 1]  # @23
            result[i] = -1.0  # @24
            unknown = first not in ids or second not in ids  # @25
            if unknown:  # @26
                continue  # @27
            source = ids[first]  # @29
            target = ids[second]  # @30
            value = [0.0] * n  # @31
            value[source] = 1.0  # @32
            queue = deque()  # @33
            queue.append(source)  # @34
            while len(queue) > 0:  # @35
                cur = queue[0]  # @36
                queue.popleft()  # @37
                if cur == target:  # @38
                    result[i] = value[cur]  # @39
                    break  # @40
                for nxt in range(n):  # @42
                    if graph[cur][nxt] > 0.0 and value[nxt] == 0.0:  # @43
                        value[nxt] = value[cur] * graph[cur][nxt]  # @44
                        queue.append(nxt)  # @45
        return result  # @50
# %%
def solve(data, s):
    edges = data.words()
    ratioTokens = data.words()
    for token in ratioTokens:
        data.check(re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?", token), "比值应为十进制实数。")
    ratios = [float(token) for token in ratioTokens]
    queries = data.words()
    data.check((1 <= len(ratios) and len(ratios) <= 8) and len(edges) == 2 * len(ratios), "等式的变量对数应与比值数相同，最多八组。")
    data.check(len(queries) % 2 == 0 and len(queries) <= 20, "查询必须成对给出，最多十组。")
    for valIn in ratios:
        data.check(0.1 <= valIn and valIn <= 10.0, "比值在 0.1 至 10 之间。")
    for itemIn in edges:
        data.check(1 <= len(itemIn) and len(itemIn) <= 8, "变量名为 1 至 8 个字母或数字。")
        for chIn in itemIn:
            data.check('a' <= chIn and chIn <= 'z' or 'A' <= chIn and chIn <= 'Z' or '0' <= chIn and chIn <= '9', "变量名只含英文字母和数字。")
    for itemIn in queries:
        data.check(1 <= len(itemIn) and len(itemIn) <= 8, "变量名为 1 至 8 个字母或数字。")
        for chIn in itemIn:
            data.check('a' <= chIn and chIn <= 'z' or 'A' <= chIn and chIn <= 'Z' or '0' <= chIn and chIn <= '9', "变量名只含英文字母和数字。")
    return [f"{x:.6f}" for x in s.calcEquation(edges, ratios, queries)]
