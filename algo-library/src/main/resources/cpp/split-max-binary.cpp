class Solution {
public:
    int splitArray(vector<int>& nums, int k) { // @5
        int low = 0; // @6
        int high = 0; // @7
        for (int x : nums) { // @8
            low = std::max(low, x); // @9
            high += x; // @10
        }
        while (low < high) { // @12
            int limit = low + (high - low) / 2; // @13
            int parts = 1; // @14
            int current = 0; // @15
            for (int x : nums) { // @16
                if (current + x > limit) { // @17
                    parts += 1; // @18
                    current = 0; // @19
                }
                current += x; // @21
            }
            if (parts <= k) { // @23
                high = limit; // @24
            } else { // @25
                low = limit + 1; // @26
            }
        }
        return low; // @29
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 20, "nums 长度应在 1 到 20 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000, "nums 每个值应在 0 至 1000000 之间。"s);
}
in.check(1 <= k && k <= int(nums.size()), "段数要在 1 到数组长度之间。"s);
return s.splitArray(nums, k);
