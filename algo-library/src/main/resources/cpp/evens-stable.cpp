class Solution {
public:
    vector<int> sortArrayByParity(vector<int>& nums) { // @5
        vector<int> out = vector<int>(int(nums.size())); // @6
        int write = 0; // @7
        for (int parity = 0; parity < 2; ++parity) { // @8
            for (int x : nums) { // @9
                if (x % 2 == parity) { // @10
                    out[write] = x; // @11
                    write += 1; // @12
                }
            }
        }
        return out; // @16
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000, "nums 每个值应在 0 至 1000000 之间。"s);
}
return s.sortArrayByParity(nums);
