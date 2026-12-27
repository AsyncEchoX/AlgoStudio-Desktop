class Solution {
public:
    double findMaxAverage(const vector<int>& nums, int k) { // @5
        long long sum = 0, best = LLONG_MIN; // @6 64 位求和，允许所有窗口都是负数
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            sum += nums[i]; // @8
            if (i >= k) { // @9
                sum -= nums[i - k]; // @10
            }
            if (i + 1 >= k) { // @12
                best = max(best, sum); // @13
            }
        }
        return double(best) / k; // @16 在除法之前转为浮点数，保留小数
    }
};
%%
auto a = in.ints();
in.check(!a.empty(), "数组必须非空");
int k = in.range(in.num(), 1, int(a.size()));
return s.findMaxAverage(a, k);
