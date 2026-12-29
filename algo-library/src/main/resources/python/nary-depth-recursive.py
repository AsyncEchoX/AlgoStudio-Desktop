class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class Node:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.children = []  # @8
    def maxDepth(self, root: Node | None) -> int:  # @10
        depth = self.height(root)  # @11
        return depth  # @12

    def height(self, node: Node | None) -> int:  # @15
        if node is None:  # @16
            return 0  # @17
        best = 0  # @19
        for child in node.children:  # @20
            sub = self.height(child)  # @21
            best = max(best, sub)  # @22
        return best + 1  # @24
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
    return s.maxDepth(root)
