class Solution {
public:
    int lenLongestFibSubseq(vector<int>& nums) { // @5
        unordered_set<int> values = unordered_set<int>(); // @6
        for (int x : nums) { // @7
            values.insert(x); // @8
        }
        int best = 0; // @10
        for (int i = 0; i < int(nums.size()); ++i) { // @11
            for (int j = i + 1; j < int(nums.size()); ++j) { // @12
                int a = nums[i]; // @13
                int b = nums[j]; // @14
                if (b - a < a && values.contains(b - a)) { // @15
                    continue; // @16
                }
                int length = 2; // @18
                while (values.contains(a + b)) { // @19
                    int nextValue = a + b; // @20
                    a = b; // @21
                    b = nextValue; // @22
                    length += 1; // @23
                }
                if (length > 2) { // @25
                    best = std::max(best, length); // @26
                }
            }
        }
        return best; // @30
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 20, "nums 长度应在 0 到 20 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。"s);
}
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] < nums[z], "输入需要严格递增。"s);
}
return s.lenLongestFibSubseq(nums);
