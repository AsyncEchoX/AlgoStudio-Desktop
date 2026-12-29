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
        tokens = []  # @17
        self.writeTree(root, tokens)  # @18
        return ",".join(tokens)  # @19

    def writeTree(self, node: Node | None, tokens: list[str]) -> None:  # @22
        if node is None:  # @23
            return  # @24
        tokens.append(str(node.val))  # @26
        tokens.append(str(len(node.children)))  # @27
        for child in node.children:  # @28
            self.writeTree(child, tokens)  # @29
        return  # @31

    def deserialize(self, encoded: str) -> Node | None:  # @34
        if len(encoded) == 0:  # @35
            return None  # @36
        tokens = encoded.split(",")  # @38
        cursor = [0] * 1  # @39
        root = self.readTree(tokens, cursor)  # @40
        return root  # @41

    def readTree(self, tokens: list[str], cursor: list[int]) -> Node | None:  # @44
        pos = cursor[0]  # @45
        node = Solution.Node(int(tokens[pos]))  # @46
        count = int(tokens[pos + 1])  # @47
        cursor[0] += 2  # @48
        for i in range(count):  # @49
            child = self.readTree(tokens, cursor)  # @50
            node.children.append(child)  # @51
        return node  # @53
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
