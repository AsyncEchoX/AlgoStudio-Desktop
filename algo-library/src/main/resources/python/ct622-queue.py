from collections import deque  # @- 导入双端队列。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class Node:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.children = []  # @8
    def cloneTree(self, root):  # @10
        if root is None:  # @11
            return None  # @12
        result = self.Node(root.val)  # @14
        src = deque()  # @15
        dst = deque()  # @16
        src.append(root)  # @17
        dst.append(result)  # @18
        while src:  # @19
            node = src.popleft()  # @20
            copy = dst.popleft()  # @21
            for child in node.children:  # @22
                fresh = self.Node(child.val)  # @23
                copy.children.append(fresh)  # @24
                src.append(child)  # @25
                dst.append(fresh)  # @26
        return result  # @29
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
    rebuilt=s.cloneTree(root)
    queueOut=[rebuilt] if rebuilt else []
    result=[str(rebuilt.val)] if rebuilt else []
    for idx,cp in enumerate(queueOut):
        data.check(idx<len(originals) and cp is not originals[idx] and cp.val==originals[idx].val and len(cp.children)==len(originals[idx].children),"副本节点有误。")
        result.append("null")
        for child in cp.children:
            queueOut.append(child)
            result.append(str(child.val))
    data.check(len(originals)==len(queueOut),"副本丢失节点。")
    while result and result[-1]=="null":
        result.pop()
    return result
