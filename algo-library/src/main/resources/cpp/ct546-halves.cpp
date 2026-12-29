class Solution {
public:
    bool splitArraySameAverage(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            total += nums[i]; // @9
        }
        int mid = (n - 1) / 2; // @11
        unordered_set<int> left; // @12
        for (int side = 0; side < 2; ++side) { // @13
            int offset = side == 0 ? 0 : mid; // @14
            int width = side == 0 ? mid : n - 1 - mid; // @15
            for (int mask = 1; mask < (1 << width); ++mask) { // @16
                int sum = 0; // @17
                for (int j = 0; j < width; ++j) { // @18
                    if ((mask & (1 << j)) != 0) { // @19
                        sum += n * nums[offset + j] - total; // @20
                    }
                }
                if (sum == 0 || (side == 1 && left.contains(-sum))) { // @23
                    return true; // @24
                }
                if (side == 0) { // @26
                    left.insert(sum); // @27
                }
            }
        }
        return false; // @31
    }
};
%%
auto a=in.ints();
in.range(int(a.size()),1,14);
for(int x:a) in.range(x,0,10000);
return s.splitArraySameAverage(a);
