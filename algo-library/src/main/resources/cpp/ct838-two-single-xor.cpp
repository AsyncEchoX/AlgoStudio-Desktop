class Solution {
public:
    vector<int> singleNumber(vector<int>& nums) { // @5
        long long diff = 0LL; // @6
        for (int x : nums) { // @7
            diff ^= x; // @8
        }
        long long mask = diff & -diff; // @10
        int a = 0; // @11
        int b = 0; // @12
        for (int x : nums) { // @13
            if ((x & mask) == 0) { // @14
                a ^= x; // @15
            } else { // @16
                b ^= x; // @17
            }
        }
        return vector<int>{a, b}; // @20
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
