class Solution {
public:
    vector<int> singleNumber(vector<int>& nums) { // @5
        unordered_map<int, int> freq = unordered_map<int, int>(); // @6
        for (int x : nums) { // @7
            freq[x] = (freq.contains(x) ? freq.at(x) : 0) + 1; // @8
        }
        vector<int> ans = vector<int>(2); // @10
        int pos = 0; // @11
        for (int x : nums) { // @12
            if (freq[x] == 1) { // @13
                ans[pos] = x; // @14
                pos += 1; // @15
            }
        }
        return ans; // @18
    }
};
%%
auto nums = in.ints();
in.check(2 <= int(nums.size()) && int(nums.size()) <= 64, "需要 2 至 64 个整数。"s);
unordered_map<int, int> freqIn = unordered_map<int, int>();
int singles = 0;
for (int xIn : nums) {
    freqIn[xIn] = (freqIn.contains(xIn) ? freqIn.at(xIn) : 0) + 1;
}
for (int xIn : nums) {
    in.check(freqIn[xIn] <= 2, "每项最多出现两次。"s);
    if (freqIn[xIn] == 1) {
        singles += 1;
    }
}
in.check(singles == 2, "必须恰好有两个值各出现一次。"s);
auto result=s.singleNumber(nums);
sort(result.begin(),result.end());
return result;
