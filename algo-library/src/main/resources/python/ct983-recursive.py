from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def str2tree(self,s):  # @10
        n = len(s)  # @11
        if n==0:  # @12
            return None  # @13
        pos = [0]  # @15
        root = self.visit(s,pos)  # @16
        return root  # @17
    def visit(self,s,pos):  # @19
        start = pos[0]  # @20
        if s[start]=="-":  # @21
            pos[0] += 1  # @22
        while pos[0]<len(s) and s[pos[0]].isdigit():  # @24
            pos[0] += 1  # @25
        value = int(s[start:pos[0]])  # @27
        node = self.TreeNode(value)  # @28
        for side in range(2):  # @29
            if pos[0]<len(s) and s[pos[0]]=="(":  # @30
                pos[0] += 1  # @31
                if s[pos[0]]!=")":  # @32
                    child = self.visit(s,pos)  # @33
                    if side==0:  # @34
                        node.left = child  # @35
                    else:  # @36
                        node.right = child  # @37
                pos[0] += 1  # @40
        return node  # @43
# %%
def solve(data,s):
    text=data.line()
    n=len(text)
    data.check(n<=80,"输入至多 80 个字符。")
    counts=[0]
    i=0
    while i<n:
        ch=text[i]
        if i==0 or (text[i-1]=="(" and ch!=")"):
            i+=int(ch=="-")
            start=i
            while i<n and "0"<=text[i]<="9":
                i+=1
            data.check(1<=i-start<=4,"节点需有一至四位数字。")
        elif ch=="(":
            counts[-1]+=1
            data.check(counts[-1]<=2,"每个节点至多两个孩子。")
            counts.append(0)
            i+=1
        else:
            data.check(ch==")" and len(counts)>1,"括号或数字位置不正确。")
            counts.pop()
            i+=1
    data.check(len(counts)==1,"括号未闭合。")
    result = []
    level = deque([s.str2tree(text)])
    while level:
        node = level.popleft()
        if not node:
            result.append("null")
        else:
            data.check(len(result) <= 512, "返回的结构不是树。")
            result.append(str(node.val))
            level.extend((node.left, node.right))
    while result and result[-1] == "null":
        result.pop()
    return result
