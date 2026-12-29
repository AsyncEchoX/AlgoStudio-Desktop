class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def runCommands(self, commands: list[str]) -> list[bool]:  # @5
        words = set()  # @6
        prefixes = set()  # @7
        ans = []  # @8
        for cmd in commands:  # @9
            word = cmd[1:]  # @10
            if cmd[0] == '+':  # @11
                words.add(word)  # @12
                for i in range(1, len(word) + 1):  # @13
                    prefixes.add(word[:i])  # @14
            else:  # @16
                ok = word in words if cmd[0] == '?' else word in prefixes  # @17
                ans.append(ok)  # @18
        return ans  # @21
# %%
def solve(data, s):
    commands = data.words()
    total = 0
    for op in commands:
        data.check((2 <= len(op) and len(op) <= 13) and op[0] in "+?^", "用 +、?、^ 加上单词。")
        total += len(op) - 1
        for i in range(1, len(op)):
            data.check('a' <= op[i] and op[i] <= 'z', "只接受小写英文字母。")
    data.check(total <= 60, "单词字母总数至多 60。")
    return s.runCommands(commands)
