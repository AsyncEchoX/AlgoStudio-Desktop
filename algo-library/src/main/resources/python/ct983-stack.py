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
        stack = []  # @15
        sides = []  # @16
        i = 0  # @17
        while i<n:  # @18
            ch = s[i]  # @19
            if ch=="(":  # @20
                sides[-1] += 1  # @21
                i += 1  # @22
                if s[i]==")":  # @23
                    i += 1  # @24
            elif ch==")":  # @26
                stack.pop()  # @27
                sides.pop()  # @28
                i += 1  # @29
            else:  # @30
                start = i  # @31
                i += 1  # @32
                while i<n and s[i].isdigit():  # @33
                    i += 1  # @34
                value = int(s[start:i])  # @36
                node = self.TreeNode(value)  # @37
                if stack:  # @38
                    parent = stack[-1]  # @39
                    if sides[-1]==1:  # @40
                        parent.left = node  # @41
                    else:  # @42
                        parent.right = node  # @43
                stack.append(node)  # @46
                sides.append(0)  # @47
        return stack[-1]  # @50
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
