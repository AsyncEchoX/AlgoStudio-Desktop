from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class Node:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.neighbors = []  # @8
    def cloneGraph(self, node: Node | None) -> Node | None:  # @10
        if node is None:  # @11
            return None  # @12
        copies = {}  # @14
        queue = deque()  # @15
        root = Solution.Node(node.val)  # @16
        copies[node] = root  # @17
        queue.append(node)  # @18
        while len(queue) > 0:  # @19
            cur = queue[0]  # @20
            queue.popleft()  # @21
            replica = copies[cur]  # @22
            for peer in cur.neighbors:  # @23
                if peer not in copies:  # @24
                    copies[peer] = Solution.Node(peer.val)  # @25
                    queue.append(peer)  # @26
                linked = copies[peer]  # @28
                replica.neighbors.append(linked)  # @29
        return root  # @32
# %%
def solve(data, s):
    n=data.num()
    data.check(0<=n<=12,"请输入 0 至 12 个节点。")
    edgesIn=data.grid()
    originals=[Solution.Node(i+1) for i in range(n)]
    for edgeIn in edgesIn:
        data.check(len(edgeIn)==2 and all(1<=i<=n for i in edgeIn),"边上的编号不正确。")
        aIn,bIn=(originals[i-1] for i in edgeIn)
        data.check(aIn is not bIn and bIn not in aIn.neighbors,"输入应为简单无向图。")
        aIn.neighbors.append(bIn)
        bIn.neighbors.append(aIn)
    node=originals[0] if n else None
    cloneResult=s.cloneGraph(node)
    reached={}
    checkQ=[]
    if cloneResult:
        checkQ.append(cloneResult)
        reached[cloneResult.val]=cloneResult
    for cp in checkQ:
        data.check(cp not in originals,"副本仍然指向原节点。")
        for nxt in cp.neighbors:
            if nxt.val not in reached:
                reached[nxt.val]=nxt
                checkQ.append(nxt)
            else:
                data.check(reached[nxt.val] is nxt,"同一节点被重复复制。")
    data.check(len(reached)==n,"请输入连通图。")
    out=[[nxt.val for nxt in reached[i].neighbors] for i in range(1,n+1)]
    data.check(out==[[v.val for v in u.neighbors] for u in originals],"邻接关系不一致。")
    return out
