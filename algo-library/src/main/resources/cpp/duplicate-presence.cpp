class Solution {
public:
    vector<int> findDuplicates(vector<int>& nums) { // @5
        vector<bool> seen = vector<bool>(int(nums.size()) + 1); // @6
        vector<int> ans = vector<int>(); // @7
        for (int x : nums) { // @8
            if (bool(seen[x])) { // @9
                ans.push_back(x); // @10
            }
            seen[x] = true; // @12
        }
        return ans; // @14
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 64, "nums 每个值应在 1 至 64 之间。"s);
}
vector<int> freq = vector<int>(int(nums.size()) + 1);
for (int x : nums) {
    in.check(x <= int(nums.size()), "数值不能超过数组长度。"s);
    freq[x] += 1;
    in.check(freq[x] <= 2, "每个值最多出现两次。"s);
}
return s.findDuplicates(nums);
