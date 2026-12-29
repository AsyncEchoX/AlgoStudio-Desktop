class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class Node:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.children = []  # @8
    def postorder(self,root):  # @10
        out = []  # @11
        stack = []  # @12
        if root:  # @13
            stack.append(root)  # @14
        while stack:  # @16
            node = stack.pop()  # @17
            out.append(node.val)  # @18
            for child in node.children:  # @19
                stack.append(child)  # @20
        out.reverse()  # @23
        return out  # @24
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
    return s.postorder(root)
