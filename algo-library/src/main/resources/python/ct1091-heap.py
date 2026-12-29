import heapq  # @- 将高度取负后作为最小堆的首关键字。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getSkyline(self, buildings: list[list[int]]) -> list[list[int]]:  # @5
        n = len(buildings)  # @6
        m = 2 * n  # @7
        xs = [0] * (m)  # @8
        for i in range(0, n):  # @9
            xs[2 * i] = buildings[i][0]  # @10
            xs[2 * i + 1] = buildings[i][1]  # @11
        xs.sort()  # @13
        order = [0] * n  # @14
        for i in range(0, n):  # @15
            order[i] = i  # @16
        order.sort(key=lambda i: buildings[i][0])  # @18
        heap = []  # @19
        p = 0  # @20
        out = []  # @21
        prev = 0  # @22
        for i in range(0, m):  # @23
            x = xs[i]  # @24
            while p < n and buildings[order[p]][0] <= x:  # @25
                id = order[p]  # @26
                heapq.heappush(heap,(-buildings[id][2],id))  # @27
                p += 1  # @28
            while heap and buildings[heap[0][1]][1] <= x:  # @30
                heapq.heappop(heap)  # @31
            h = -heap[0][0] if heap else 0  # @33
            if h != prev:  # @34
                out.append([x,h])  # @35
                prev = h  # @36
        return out  # @39
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=18 and (len(a)==0 or len(a[0])==3),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,2147483647)
    data.check(all(l<r and h>0 for l,r,h in a),"建筑宽高必须为正。")
    return s.getSkyline(a)
