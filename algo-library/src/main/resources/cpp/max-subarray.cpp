class Solution {
public:
    int maxSubArray(const vector<int>& nums) { // @5
        int end = nums[0], best = nums[0]; // @6
        int start = 0, left = 0, right = 1; // @7
        for (int i = 1; i < int(nums.size()); ++i) { // @8
            if (end < 0) { // @9
                start = i; // @10
            }
            end = max(nums[i], end + nums[i]); // @12
            if (end > best) { // @13
                best = end; // @14
                left = start; // @15
                right = i + 1; // @16
            }
        }
        return best; // @19
    }
};
%%
auto a = in.ints();
in.check(!a.empty() && a.size() <= 80, "请输入 1～80 个整数");
for (int x : a) in.range(x, -10000000, 10000000);
return s.maxSubArray(a);
