from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class Node:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.children = []  # @8
    def roundTrip(self, root: Node | None) -> Node | None:  # @10
        encoded = self.serialize(root)  # @11
        restored = self.deserialize(encoded)  # @12
        return restored  # @13

    def serialize(self, root: Node | None) -> str:  # @16
        if root is None:  # @17
            return ""  # @18
        tokens = []  # @20
        tokens.append(str(root.val))  # @21
        queue = deque()  # @22
        queue.append(root)  # @23
        while len(queue) > 0:  # @24
            node = queue[0]  # @25
            queue.popleft()  # @26
            tokens.append(str(len(node.children)))  # @27
            for child in node.children:  # @28
                tokens.append(str(child.val))  # @29
                queue.append(child)  # @30
        return ",".join(tokens)  # @33

    def deserialize(self, encoded: str) -> Node | None:  # @36
        if len(encoded) == 0:  # @37
            return None  # @38
        tokens = encoded.split(",")  # @40
        root = Solution.Node(int(tokens[0]))  # @41
        queue = deque()  # @42
        queue.append(root)  # @43
        pos = 1  # @44
        while len(queue) > 0:  # @45
            node = queue[0]  # @46
            queue.popleft()  # @47
            count = int(tokens[pos])  # @48
            pos += 1  # @49
            for i in range(count):  # @50
                child = Solution.Node(int(tokens[pos]))  # @51
                pos += 1  # @52
                node.children.append(child)  # @53
                queue.append(child)  # @54
        return root  # @57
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
    rebuilt=s.roundTrip(root)
    queueOut=[rebuilt] if rebuilt else []
    result=[str(rebuilt.val)] if rebuilt else []
    for idx,cp in enumerate(queueOut):
        data.check(idx<len(originals) and cp is not originals[idx] and cp.val==originals[idx].val and len(cp.children)==len(originals[idx].children),"序列化往返后节点有误。")
        result.append("null")
        for child in cp.children:
            queueOut.append(child)
            result.append(str(child.val))
    data.check(len(originals)==len(queueOut),"反序列化丢失节点。")
    while result and result[-1]=="null":
        result.pop()
    return result
