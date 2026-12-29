class Solution {
public:
    vector<int> subSort(const vector<int>& a) { // @5
        auto ordered = a; // @6
        sort(ordered.begin(), ordered.end()); // @7
        int left = -1, right = -1; // @8
        for (int i = 0; i < int(a.size()); i++) { // @9
            if (a[i] != ordered[i]) { // @10
                if (left == -1) { // @11
                    left = i; // @12
                }
                right = i; // @14
            }
        }
        return {left, right}; // @17
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.subSort(nums);
