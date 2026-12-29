from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class Node:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.children = []  # @8
    def levelOrder(self, root: Node | None) -> list[list[int]]:  # @10
        answer = []  # @11
        queue = deque()  # @12
        if root is not None:  # @13
            queue.append(root)  # @14
        while len(queue) > 0:  # @16
            count = len(queue)  # @17
            row = []  # @18
            for i in range(count):  # @19
                node = queue[0]  # @20
                queue.popleft()  # @21
                row.append(node.val)  # @22
                for child in node.children:  # @23
                    queue.append(child)  # @24
            answer.append(row)  # @27
        return answer  # @29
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
