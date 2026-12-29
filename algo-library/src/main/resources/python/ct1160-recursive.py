class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class Node:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.children = []  # @8
    class TreeNode:  # @10
        def __init__(self,value):  # @11
            self.val=value  # @12
            self.left=None  # @13
            self.right=None  # @14
    def roundTrip(self,root):  # @16
        binary=self.encode(root)  # @17
        rebuilt=self.decode(binary)  # @18
        return rebuilt  # @19
    def encode(self,root):  # @21
        if not root:  # @22
            return None  # @23
        binary=self.TreeNode(root.val)  # @25
        prev=None  # @26
        for child in root.children:  # @27
            part=self.encode(child)  # @28
            if prev is None:  # @29
                binary.left=part  # @30
            else:  # @31
                prev.right=part  # @32
            prev=part  # @34
        return binary  # @36
    def decode(self,binary):  # @38
        if not binary:  # @39
            return None  # @40
        root=self.Node(binary.val)  # @42
        cur=binary.left  # @43
        while cur:  # @44
            child=self.decode(cur)  # @45
            root.children.append(child)  # @46
            cur=cur.right  # @47
        return root  # @49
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
