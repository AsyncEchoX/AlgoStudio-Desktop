class Solution {
public:
    vector<long long> productExceptSelf(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<long long> left = vector<long long>(n); // @7
        vector<long long> right = vector<long long>(n); // @8
        vector<long long> ans = vector<long long>(n); // @9
        if (n == 0) { // @10
            return ans; // @11
        }
        left[0] = static_cast<long long>(1); // @13
        right[n - 1] = static_cast<long long>(1); // @14
        for (int i = 1; i < n; ++i) { // @15
            left[i] = [&] { long long product; if (__builtin_mul_overflow(left[i - 1], nums[i - 1], &product)) throw overflow_error("乘积越界"); return product; }(); // @16
        }
        for (int j = n - 2; j > -1; --j) { // @18
            right[j] = [&] { long long product; if (__builtin_mul_overflow(right[j + 1], nums[j + 1], &product)) throw overflow_error("乘积越界"); return product; }(); // @19
        }
        for (int i = 0; i < n; ++i) { // @21
            ans[i] = [&] { long long product; if (__builtin_mul_overflow(left[i], right[i], &product)) throw overflow_error("乘积越界"); return product; }(); // @22
        }
        return ans; // @24
    }
};
%%
auto nums = in.ints();
return s.productExceptSelf(nums);
