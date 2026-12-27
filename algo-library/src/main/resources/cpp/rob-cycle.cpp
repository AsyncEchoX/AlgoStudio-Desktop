class Solution {
public:
    int rob(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        if (n == 0) { // @7
            return 0; // @8
        }
        if (n == 1) { // @10
            return nums[0]; // @11
        }
        int a = line(nums, 0, n - 1); // @13
        int b = line(nums, 1, n); // @14
        return max(a, b); // @15
    }
private:
    int line(const vector<int>& nums, int left, int right) { // @18
        int prev2 = 0, prev1 = 0; // @19
        for (int i = left; i < right; ++i) { // @20
            int cur = max(prev1, prev2 + nums[i]); // @21
            prev2 = prev1; // @22
            prev1 = cur; // @23
        }
        return prev1; // @25
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 60, "请输入 0～60 个整数");
for (int x : a) in.range(x, 0, 10000000);
return s.rob(a);
