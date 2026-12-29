class Solution {
public:
    int threeSumSmaller(const vector<int>& nums, int target) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        vector<int> a = nums; // @8
        sort(a.begin(), a.end()); // @9
        for (int i = 0; i < n - 2; ++i) { // @10
            int left = i + 1; // @11
            int right = n - 1; // @12
            while (left < right) { // @13
                int sum = a[i] + a[left] + a[right]; // @14
                if (sum < target) { // @15
                    total += right - left; // @16
                    ++left; // @17
                } else { // @18
                    --right; // @19
                }
            }
        }
        return total; // @23
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),0,32);
for(int z:a) in.range(z,-100,100);
int b=in.range(in.num(),-100,100);
return s.threeSumSmaller(a, b);
