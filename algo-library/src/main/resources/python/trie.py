class Solution:  # @4 把解法和辅助方法放在同一类中。
    class Trie:  # @5
        def __init__(self):  # @8
            self.root = Solution.Node()  # @6

        def insert(self, word: str) -> None:  # @11
            p = self.root  # @12
            for i in range(len(word)):  # @13
                k = ord(word[i]) - ord('a')  # @14
                if p.child[k] is None:  # @15
                    p.child[k] = Solution.Node()  # @16
                p = p.child[k]  # @18
            p.end = True  # @20

        def search(self, word: str) -> bool:  # @23
            p = self.walk(word)  # @24
            ok = p is not None and p.end  # @25
            return ok  # @26

        def startsWith(self, prefix: str) -> bool:  # @29
            p = self.walk(prefix)  # @30
            return p is not None  # @31

        def walk(self, word: str):  # @34
            p = self.root  # @35
            for i in range(len(word)):  # @36
                p = p.child[ord(word[i]) - ord('a')]  # @37
                if p is None:  # @38
                    return None  # @39
            return p  # @42

    class Node:  # @47
        def __init__(self):  # @- 初始化当前实例的独立状态。
            self.child = [None] * 26  # @48 没有经过的字母保持 None
            self.end = False  # @49

    def apply(self, commands: list[str]) -> list[bool]:  # @52
        tree = Solution.Trie()  # @53
        out = []  # @54
        for cmd in commands:  # @55
            word = cmd[1:]  # @56
            match cmd[0]:  # @57
                case '+':  # @- 匹配当前操作后执行该分支。
                    tree.insert(word)  # @58
                case '?':  # @- 匹配当前操作后执行该分支。
                    out.append(tree.search(word))  # @59
                case '^':  # @- 匹配当前操作后执行该分支。
                    out.append(tree.startsWith(word))  # @60
                case _:  # @- 匹配当前操作后执行该分支。
                    raise ValueError('未知指令')  # @61
        return out  # @64
# %%
def solve(data, s):
    commands = data.words()
    total = 0
    for cmd in commands:
        data.check(re.fullmatch('[+?^][a-z]{1,12}', cmd), '操作为 +词、?词 或 ^前缀，使用 1 至 12 个小写字母')
        total += len(cmd) - 1
    data.check(total <= 60, '全部操作最多演示 60 个字母')
    return s.apply(commands)
