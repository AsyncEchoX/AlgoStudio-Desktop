class Solution {
public:
    vector<long long> constructArr(const vector<int>& a) { // @5
        int n = int(a.size()); // @6
        vector<long long> ans(n); // @7
        int base = 1; // @8
        while (base < n) { // @9
            base *= 2; // @10
        }
        vector<long long> inside(2 * base); // @12
        vector<long long> outside(2 * base); // @13
        for (int i = 0; i < base; ++i) { // @14
            inside[base + i] = i < n ? a[i] : 1; // @15
        }
        for (int p = base - 1; p >= 1; --p) { // @17
            inside[p] = inside[2 * p] * inside[2 * p + 1]; // @18
        }
        outside[1] = 1; // @20
        for (int p = 1; p < base; ++p) { // @21
            outside[2 * p] = outside[p] * inside[2 * p + 1]; // @22
            outside[2 * p + 1] = outside[p] * inside[2 * p]; // @23
        }
        for (int i = 0; i < n; ++i) { // @25
            ans[i] = outside[base + i]; // @26
        }
        return ans; // @28
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),0,18);
for(int z:a) in.range(z,-9,9);
return s.constructArr(a);
