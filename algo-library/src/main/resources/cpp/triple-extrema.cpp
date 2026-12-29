class Solution {
public:
    int maximumProduct(vector<int>& nums) { // @5
        int first = -1001; // @6
        int second = -1001; // @7
        int third = -1001; // @8
        int low = 1001; // @9
        int nextLow = 1001; // @10
        for (int x : nums) { // @11
            if (x > first) { // @12
                third = second; // @13
                second = first; // @14
                first = x; // @15
            } else { // @16
                if (x > second) { // @17
                    third = second; // @18
                    second = x; // @19
                } else { // @20
                    third = std::max(third, x); // @21
                }
            }
            if (x < low) { // @24
                nextLow = low; // @25
                low = x; // @26
            } else { // @27
                nextLow = std::min(nextLow, x); // @28
            }
        }
        return std::max(first * second * third, low * nextLow * first); // @31
    }
};
%%
auto nums = in.ints();
in.check(3 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 3 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000 <= item && item <= 1000, "nums 每个值应在 -1000 至 1000 之间。"s);
}
return s.maximumProduct(nums);
