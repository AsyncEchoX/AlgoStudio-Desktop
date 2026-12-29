class Solution {
public:
    vector<int> maxSlidingWindow(const vector<int>& nums, int k) { // @5
        vector<int> ans(nums.size() - k + 1); // @6
        for (int left = 0; left + k <= int(nums.size()); ++left) { // @7
            int best = nums[left]; // @8
            for (int j = left + 1; j < left + k; ++j) { // @9
                best = max(best, nums[j]); // @10
            }
            ans[left] = best; // @12
        }
        return ans; // @14
    }
};
%%
auto a = in.ints();
in.check(!a.empty(), "数组必须非空");
int k = in.range(in.num(), 1, int(a.size()));
return s.maxSlidingWindow(a, k);
