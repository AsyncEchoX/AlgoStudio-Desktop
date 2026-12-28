class Solution {
public:
    int maxProduct(vector<int>& a) { // @5
        int best = a[0]; // @6
        for (int l = 0; l < int(a.size()); l++) { // @7
            int p = 1; // @8
            for (int r = l; r < int(a.size()); r++) { // @9
                p = checked(p, a[r]); // @10
                best = max(best, p); // @11
            }
        }
        return best; // @14
    }
    int checked(int a, int b) { // 逐次检查整数乘法
    long long p = 1LL * a * b; // 先扩大位宽
    if (p < INT_MIN || p > INT_MAX) throw overflow_error("连续段乘积超出范围"); // 越界时停止
    return int(p); // 转回题目要求的整数
    }
};
%%
auto nums = in.ints();
in.check(!nums.empty() && nums.size() <= 40, "请输入 1～40 个整数");
return s.maxProduct(nums);
