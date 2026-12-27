class Solution {
public:
    int findKthLargest(const vector<int>& nums, int k) { // @5
        priority_queue<int, vector<int>, greater<int>> high; // @6 小根堆保存当前最大的 k 个值
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            int x = nums[i]; // @8
            if (int(high.size()) < k) { // @9
                high.push(x); // @10
            } else if (x > high.top()) { // @11
                int old = high.top(); high.pop(); // @12 取出并淘汰当前最小的候选
                high.push(x); // @13
            }
        }
        return high.top(); // @16
    }
};
%%
auto a = in.ints();
in.check(!a.empty(), "数组必须非空");
int k = in.range(in.num(), 1, int(a.size()));
return s.findKthLargest(a, k);
