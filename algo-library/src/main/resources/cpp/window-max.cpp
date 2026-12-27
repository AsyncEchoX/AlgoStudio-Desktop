class Solution {
public:
    vector<int> maxSlidingWindow(const vector<int>& nums, int k) { // @5
        vector<int> ans(nums.size() - k + 1); // @6
        deque<int> q; // @7 双端队列只保存候选下标
        for (int i = 0; i < int(nums.size()); ++i) { // @8
            int left = i - k + 1; // @9
            if (!q.empty() && q.front() < left) { // @10
                int expired = q.front(); q.pop_front(); // @11 保存并移除已经离开窗口的下标
            }
            while (!q.empty()) { // @13
                int j = q.back(); // @14
                if (nums[j] > nums[i]) break; // @15
                q.pop_back(); // @16
            }
            q.push_back(i); // @18
            if (left >= 0) { // @19
                ans[left] = nums[q.front()]; // @20
            }
        }
        return ans; // @23
    }
};
%%
auto a = in.ints();
in.check(!a.empty(), "数组必须非空");
int k = in.range(in.num(), 1, int(a.size()));
return s.maxSlidingWindow(a, k);
