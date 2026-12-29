class Solution {
public:
    vector<int> missingTwo(const vector<int>& nums) { // @5
        int n = int(nums.size()) + 2; // @6
        int sum = n * (n + 1) / 2; // @7
        for (int v : nums) { // @8
            sum -= v; // @9
        }
        int mid = sum / 2; // @11
        int small = mid * (mid + 1) / 2; // @12
        for (int v : nums) { // @13
            if (v <= mid) { // @14
                small -= v; // @15
            }
        }
        return {small, sum - small}; // @18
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
