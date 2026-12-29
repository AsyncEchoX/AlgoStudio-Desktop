import heapq  # @- 按距离和下标顺序归并。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def smallestDistancePair(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        nums.sort()  # @7
        heap = []  # @8
        for i in range(0, n - 1):  # @9
            heapq.heappush(heap,(nums[i+1]-nums[i],i,i+1))  # @10
        answer = 0  # @12
        for t in range(0, k):  # @13
            item = heapq.heappop(heap)  # @14
            answer = item[0]  # @15
            i = item[1]  # @16
            j = item[2] + 1  # @17
            if j < n:  # @18
                heapq.heappush(heap,(nums[j]-nums[i],i,j))  # @19
        return answer  # @22
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=16,"数据尺寸无效。")
    for x in a: data.range(x,0,1000000)
    k=data.range(data.num(),1,120)
    data.check(2 * k <= len(a) * (len(a) - 1),"数对数量不足。")
    return s.smallestDistancePair(a,k)
