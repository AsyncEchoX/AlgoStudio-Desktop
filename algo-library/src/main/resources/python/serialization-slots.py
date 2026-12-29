class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isValidSerialization(self, preorder: str) -> bool:  # @5
        slots = 1  # @6
        for i in range(len(preorder)):  # @7
            if i > 0 and preorder[i - 1] != ',':  # @8
                continue  # @9
            if slots == 0:  # @11
                return False  # @12
            slots -= 1  # @14
            if preorder[i] != '#':  # @15
                slots += 2  # @16
        return slots == 0  # @19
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
