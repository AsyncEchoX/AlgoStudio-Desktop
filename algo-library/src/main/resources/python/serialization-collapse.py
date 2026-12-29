class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isValidSerialization(self, preorder: str) -> bool:  # @5
        items = preorder.split(",")  # @6
        stack = []  # @7
        for item in items:  # @8
            stack.append(item)  # @9
            while len(stack) >= 3:  # @10
                n = len(stack)  # @11
                notLeaf = stack[n - 3] == "#" or stack[n - 2] != "#" or stack[n - 1] != "#"  # @12
                if notLeaf:  # @13
                    break  # @14
                stack.pop()  # @16
                stack.pop()  # @17
                stack.pop()  # @18
                stack.append("#")  # @19
        return len(stack) == 1 and stack[0] == "#"  # @22
# %%
def solve(data, s):
    preorder = data.line()
    data.check(1 <= len(preorder) and len(preorder) <= 150, "preorder 长度应在 1 到 150 之间。")
    for symbol in preorder:
        data.check(symbol in "0123456789#,-", "请对照题目限定的字符范围输入。")
    cellsIn = preorder.split(",")
    data.check(len(cellsIn) <= 48, "至多 48 项。")
    for cellIn in cellsIn:
        if cellIn != "#":
            data.check(len(cellIn) > 0, "逗号之间不能留空。")
            leftIn = 1 if cellIn[0] == '-' else 0
            data.check(1 <= len(cellIn) - leftIn and len(cellIn) - leftIn <= 9, "请输入一至九位整数或空标记。")
            for jIn in range(leftIn, len(cellIn)):
                data.check('0' <= cellIn[jIn] and cellIn[jIn] <= '9', "每个非空节点必须写为整数。")
    return s.isValidSerialization(preorder)
