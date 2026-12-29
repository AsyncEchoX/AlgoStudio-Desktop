class Solution {
public:
    vector<long long> constructArr(const vector<int>& a) { // @5
        int n = int(a.size()); // @6
        vector<long long> ans(n); // @7
        long long left = 1; // @8
        for (int i = 0; i < n; ++i) { // @9
            ans[i] = left; // @10
            left *= a[i]; // @11
        }
        long long right = 1; // @13
        for (int i = n - 1; i >= 0; --i) { // @14
            ans[i] *= right; // @15
            right *= a[i]; // @16
        }
        return ans; // @18
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),0,18);
for(int z:a) in.range(z,-9,9);
return s.constructArr(a);
