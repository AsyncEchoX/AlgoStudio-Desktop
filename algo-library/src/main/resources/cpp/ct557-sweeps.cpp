class Solution {
public:
    vector<int> subSort(const vector<int>& a) { // @5
        int high = INT_MIN, low = INT_MAX; // @6
        int left = -1, right = -1; // @7
        for (int i = 0; i < int(a.size()); i++) { // @8
            int j = int(a.size()) - 1 - i; // @9
            if (a[i] < high) { // @10
                right = i; // @11
            }
            if (a[j] > low) { // @13
                left = j; // @14
            }
            high = max(high, a[i]); // @16
            low = min(low, a[j]); // @17
        }
        return {left, right}; // @19
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.subSort(nums);
