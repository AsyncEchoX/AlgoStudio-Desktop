class Solution {
public:
    vector<long long> productExceptSelf(const vector<int>& a) { // @5
        int n = int(a.size()); // @6
        vector<long long> ans(n); // @7
        if (n == 0) { // @8
            return ans; // @9
        }
        ans[0] = 1; // @11
        for (int i = 1; i < n; ++i) { // @12
            ans[i] = multiply(ans[i - 1], a[i - 1]); // @13
        }
        long long right = 1; // @15
        for (int i = n - 1; i >= 0; --i) { // @16
            ans[i] = multiply(ans[i], right); // @17
            if (i > 0) { // @18
                right = multiply(right, a[i]); // @19
            }
        }
        return ans; // @22
    }
private:
    long long multiply(long long x, long long y) { // 检查 64 位有符号乘法的范围
        long long value; // 保存经过检查的乘积
        if (__builtin_mul_overflow(x, y, &value)) throw overflow_error("乘积超出范围"); // GCC 同时计算并检测溢出
        return value; // 只有数值可表示时才返回
    }
};
%%
return s.productExceptSelf(in.ints());
