class Solution {
public:
    int maxProduct(vector<int>& a) { // @5
        int best = a[0]; // @6
        int front = 1, back = 1; // @7
        for (int i = 0; i < int(a.size()); i++) { // @8
            int j = int(a.size()) - 1 - i; // @9
            front = checked(front, a[i]); // @10
            back = checked(back, a[j]); // @11
            best = max(best, max(front, back)); // @12
            if (front == 0) { // @13
                front = 1; // @14
            }
            if (back == 0) { // @16
                back = 1; // @17
            }
        }
        return best; // @20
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
