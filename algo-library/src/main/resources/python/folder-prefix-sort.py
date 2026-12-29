class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeSubfolders(self, folder: list[str]) -> list[str]:  # @5
        ordered = folder.copy()  # @6
        ordered.sort()  # @7
        keep = set()  # @8
        parent = ""  # @9
        for path in ordered:  # @10
            if parent == "" or not path.startswith(parent + "/"):  # @11
                keep.add(path)  # @12
                parent = path  # @13
        result = []  # @16
        for path in folder:  # @17
            if path in keep:  # @18
                result.append(path)  # @19
        return result  # @22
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
