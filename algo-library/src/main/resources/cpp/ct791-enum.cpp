class Solution {
public:
    int threeSumSmaller(const vector<int>& nums, int target) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        for (int i = 0; i < n - 2; ++i) { // @8
            for (int j = i + 1; j < n - 1; ++j) { // @9
                int pair = nums[i] + nums[j]; // @10
                for (int k = j + 1; k < n; ++k) { // @11
                    if (pair + nums[k] < target) { // @12
                        ++total; // @13
                    }
                }
            }
        }
        return total; // @18
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),0,32);
for(int z:a) in.range(z,-100,100);
int b=in.range(in.num(),-100,100);
return s.threeSumSmaller(a, b);
