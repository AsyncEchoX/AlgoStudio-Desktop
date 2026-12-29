class Solution {
public:
    int findMaximumXOR(vector<int>& nums) { // @5
        int maximum = 0; // @6
        for (int x : nums) { // @7
            maximum = std::max(maximum, x); // @8
        }
        int shift = 30; // @10
        while (shift > 0 && maximum >> shift == 0) { // @11
            shift -= 1; // @12
        }
        int best = 0; // @14
        for (int bit = shift; bit > -1; --bit) { // @15
            best = best << 1; // @16
            int candidate = best | 1; // @17
            unordered_set<int> seen = unordered_set<int>(); // @18
            for (int value : nums) { // @19
                int prefix = value >> bit; // @20
                if (seen.contains(prefix ^ candidate)) { // @21
                    best = candidate; // @22
                    break; // @23
                }
                seen.insert(prefix); // @25
            }
        }
        return best; // @28
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 16, "nums 长度应在 1 到 16 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 2147483647, "nums 每个值应在 0 至 2147483647 之间。"s);
}
return s.findMaximumXOR(nums);
