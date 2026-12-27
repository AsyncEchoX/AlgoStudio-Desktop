class Solution {
public:
    int minSubArrayLen(int target, const vector<int>& nums) { // @5
        int left = 0, best = int(nums.size()) + 1; // @6
        long long sum = 0; // @7 使用 64 位和，避免累加正数时越界
        for (int right = 0; right < int(nums.size()); ++right) { // @8
            sum += nums[right]; // @9
            while (sum >= target) { // @10
                best = min(best, right - left + 1); // @11
                sum -= nums[left++]; // @12
            }
        }
        return best > int(nums.size()) ? 0 : best; // @15
    }
};
%%
auto a = in.ints();
for (int x : a) in.check(x > 0, "此窗口算法需要所有元素都是正数");
int target = in.range(in.num(), 1, INT_MAX);
return s.minSubArrayLen(target, a);
