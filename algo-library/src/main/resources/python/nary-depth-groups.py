class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class Node:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.children = []  # @8
    def levelOrder(self, root: Node | None) -> list[list[int]]:  # @10
        result = []  # @11
        self.collect(root, 0, result)  # @12
        return result  # @13

    def collect(self, node: Node | None, depth: int, result: list[list[int]]) -> None:  # @16
        if node is None:  # @17
            return  # @18
        if len(result) == depth:  # @20
            result.append([])  # @21
        result[depth].append(node.val)  # @23
        for child in node.children:  # @24
            self.collect(child, depth + 1, result)  # @25
        return  # @27
# %%
def solve(data, s):
    tokens=data.words()
    data.check(len(tokens)<=48,"层序输入至多 48 项。")
    root=Solution.Node(data.integer(tokens[0])) if tokens else None
    originals=[root] if root else []
    p=1
    parent=0
    while p<len(tokens):
        data.check(parent<len(originals) and tokens[p]=="null","每组孩子前应有 null 和对应的父节点。")
        p+=1
        while p<len(tokens) and tokens[p]!="null":
            child=Solution.Node(data.integer(tokens[p]))
            p+=1
            originals[parent].children.append(child)
            originals.append(child)
        parent+=1
    return s.levelOrder(root)
