class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeSubfolders(self, folder: list[str]) -> list[str]:  # @5
        children = []  # @6
        children.append({})  # @7
        ends = set()  # @8
        for path in folder:  # @9
            body = path[1:]  # @10
            parts = body.split("/")  # @11
            node = 0  # @12
            for part in parts:  # @13
                if part not in children[node]:  # @14
                    children[node][part] = len(children)  # @15
                    children.append({})  # @16
                node = children[node][part]  # @18
            ends.add(node)  # @20
        result = []  # @22
        for path in folder:  # @23
            body = path[1:]  # @24
            parts = body.split("/")  # @25
            node = 0  # @26
            nested = False  # @27
            for part in parts:  # @28
                if node in ends:  # @29
                    nested = True  # @30
                    break  # @31
                node = children[node][part]  # @33
            if not nested:  # @35
                result.append(path)  # @36
        return result  # @39
# %%
def solve(data, s):
    folder = data.words()
    data.check(len(folder) <= 20, "至多输入 20 条路径。")
    seenIn = set()
    totalIn = 0
    for pathIn in folder:
        totalIn += len(pathIn)
        data.check(totalIn <= 160 and len(pathIn) >= 2 and pathIn[0] == '/' and pathIn[len(pathIn) - 1] != '/', "路径须以斜杠开头，以目录名结尾，总长至多 160。")
        data.check(pathIn not in seenIn, "请勿输入重复路径。")
        seenIn.add(pathIn)
        for iIn in range(1, len(pathIn)):
            chIn = pathIn[iIn]
            data.check('a' <= chIn and chIn <= 'z' or chIn == '/' and pathIn[iIn - 1] != '/', "每级目录须为非空小写字母串。")
    return s.removeSubfolders(folder)
