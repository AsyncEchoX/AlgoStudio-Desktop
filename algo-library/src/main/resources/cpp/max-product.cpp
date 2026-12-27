class Solution {
public:
    int maxProduct(const vector<int>& nums) { // @5
        int hi = nums[0], lo = nums[0], best = nums[0]; // @6
        for (int i = 1; i < int(nums.size()); ++i) { // @7
            int x = nums[i]; // @8
            int p = checked(hi, x); // @9 延长旧最大乘积，计算时检查范围
            int q = checked(lo, x); // @10 延长旧最小乘积，仍要使用上一轮极值
            hi = max({x, p, q}); // @11
            lo = min({x, p, q}); // @12
            best = max(best, hi); // @13
        }
        return best; // @15
    }
private:
    int checked(int a, int b) { // 避免有符号 int 乘法越界
        long long value = 1LL * a * b; // 先扩展为 64 位再乘
        if (value < INT_MIN || value > INT_MAX) throw overflow_error("连续段乘积超出 int 范围"); // 越界时明确停止
        return int(value); // 仅在范围内转回 32 位
    }
};
%%
auto nums = in.ints();
in.check(!nums.empty() && nums.size() <= 40, "请输入 1～40 个整数");
return s.maxProduct(nums);
