class Solution {
public:
    bool increasingTriplet(vector<int>& nums) { // @5
        int first = 2147483647; // @6
        int second = 2147483647; // @7
        for (int x : nums) { // @8
            if (x <= first) { // @9
                first = x; // @10
            } else { // @11
                if (x <= second) { // @12
                    second = x; // @13
                } else { // @14
                    return true; // @15
                }
            }
        }
        return false; // @19
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.increasingTriplet(nums);
