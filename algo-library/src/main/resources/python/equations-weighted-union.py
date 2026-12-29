class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def calcEquation(self, edges: list[str], ratios: list[float], queries: list[str]) -> list[float]:  # @5
        ids = {}  # @6
        for name in edges:  # @7
            if name not in ids:  # @8
                ids[name] = len(ids)  # @9
        n = len(ids)  # @12
        parent = [0] * n  # @13
        sizes = [0] * n  # @14
        weight = [0.0] * n  # @15
        for i in range(n):  # @16
            parent[i] = i  # @17
            sizes[i] = 1  # @18
            weight[i] = 1.0  # @19
        for i in range(len(ratios)):  # @21
            x = ids[edges[2 * i]]  # @22
            y = ids[edges[2 * i + 1]]  # @23
            a = self.findRoot(x, parent, weight)  # @24
            b = self.findRoot(y, parent, weight)  # @25
            if a == b:  # @26
                continue  # @27
            ratio = ratios[i] * weight[y] / weight[x]  # @29
            if sizes[a] <= sizes[b]:  # @30
                parent[a] = b  # @31
                weight[a] = ratio  # @32
                sizes[b] += sizes[a]  # @33
            else:  # @34
                parent[b] = a  # @35
                weight[b] = 1.0 / ratio  # @36
                sizes[a] += sizes[b]  # @37
        result = [0.0] * (len(queries) // 2)  # @40
        for i in range(len(result)):  # @41
            first = queries[2 * i]  # @42
            second = queries[2 * i + 1]  # @43
            result[i] = -1.0  # @44
            if first in ids and second in ids:  # @45
                x = ids[first]  # @46
                y = ids[second]  # @47
                a = self.findRoot(x, parent, weight)  # @48
                b = self.findRoot(y, parent, weight)  # @49
                if a == b:  # @50
                    result[i] = weight[x] / weight[y]  # @51
        return result  # @55

    def findRoot(self, x: int, parent: list[int], weight: list[float]) -> int:  # @58
        if parent[x] == x:  # @59
            return x  # @60
        prev = parent[x]  # @62
        root = self.findRoot(prev, parent, weight)  # @63
        weight[x] *= weight[prev]  # @64
        parent[x] = root  # @65
        return root  # @66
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
