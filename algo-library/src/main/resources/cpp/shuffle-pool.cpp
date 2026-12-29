class Solution {
public:
    vector<vector<int>> simulate(vector<int>& nums, vector<int>& draws) { // @5
        vector<int> original = nums; // @6
        vector<int> shuffled = shuffle(original, draws); // @7
        vector<int> restored = reset(original); // @8
        vector<vector<int>> ans = vector<vector<int>>(); // @9
        ans.push_back(shuffled); // @10
        ans.push_back(restored); // @11
        return ans; // @12
    }

    vector<int> reset(vector<int>& original) { // @15
        return original; // @16
    }

    vector<int> shuffle(vector<int>& original, vector<int>& draws) { // @19
        vector<int> pool = vector<int>(); // @20
        for (int value : original) { // @21
            pool.push_back(value); // @22
        }
        vector<int> result = vector<int>(int(original.size())); // @24
        for (int i = int(original.size()) - 1; i > -1; --i) { // @25
            int j = draws[i]; // @26
            result[i] = pool[j]; // @27
            pool[j] = pool.back(); // @28
            pool.pop_back(); // @29
        }
        return result; // @31
    }
};
%%
auto nums = in.ints();
auto draws = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 40, "nums 长度应在 0 到 40 之间。"s);
for (int item : nums) {
    in.check(-10000 <= item && item <= 10000, "nums 每个值应在 -10000 至 10000 之间。"s);
}
in.check(int(nums.size()) == int(draws.size()), "每个下标都需要一个签值。"s);
unordered_set<int> unique = unordered_set<int>();
for (int idx = 0; idx < int(nums.size()); ++idx) {
    in.check(0 <= draws[idx] && draws[idx] <= idx, "签值必须在零至当前下标之间。"s);
    unique.insert(nums[idx]);
}
in.check(int(unique.size()) == int(nums.size()), "本题的初始值应各不相同。"s);
return s.simulate(nums, draws);
