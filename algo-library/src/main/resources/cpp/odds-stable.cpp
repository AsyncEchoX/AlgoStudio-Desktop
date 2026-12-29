class Solution {
public:
    vector<int> exchange(vector<int>& nums) { // @5
        vector<int> ans = vector<int>(int(nums.size())); // @6
        int pos = 0; // @7
        for (int parity = 1; parity > -1; --parity) { // @8
            for (int x : nums) { // @9
                if ((x & 1) == parity) { // @10
                    ans[pos] = x; // @11
                    pos += 1; // @12
                }
            }
        }
        return ans; // @16
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.exchange(nums);
