class Solution {
public:
    vector<int> missingTwo(const vector<int>& nums) { // @5
        int n = int(nums.size()) + 2; // @6
        int both = 0; // @7
        for (int v = 1; v <= n; ++v) { // @8
            both ^= v; // @9
        }
        for (int v : nums) { // @11
            both ^= v; // @12
        }
        int bit = both & -both; // @14
        int x = 0; // @15
        for (int v = 1; v <= n; ++v) { // @16
            if ((v & bit) != 0) { // @17
                x ^= v; // @18
            }
        }
        for (int v : nums) { // @21
            if ((v & bit) != 0) { // @22
                x ^= v; // @23
            }
        }
        int y = both ^ x; // @26
        return {min(x,y), max(x,y)}; // @27
    }
};
%%
auto a=in.ints();
in.range(int(a.size()),0,80);
unordered_set<int> seen;
for(int v:a) {
    in.range(v,1,int(a.size())+2);
    in.check(seen.insert(v).second,"编号不可重复。");
}
return s.missingTwo(a);
