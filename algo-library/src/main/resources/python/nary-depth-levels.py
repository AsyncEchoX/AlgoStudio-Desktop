from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class Node:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.children = []  # @8
    def maxDepth(self, root: Node | None) -> int:  # @10
        queue = deque()  # @11
        if root is not None:  # @12
            queue.append(root)  # @13
        depth = 0  # @15
        while len(queue) > 0:  # @16
            count = len(queue)  # @17
            for i in range(count):  # @18
                current = queue[0]  # @19
                queue.popleft()  # @20
                for child in current.children:  # @21
                    queue.append(child)  # @22
            depth += 1  # @25
        return depth  # @27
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
