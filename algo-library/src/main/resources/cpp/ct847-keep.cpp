class Solution {
public:
    int minDifference(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        if (n <= 4) { // @7
            return 0; // @8
        }
        int best = 2000000000; // @10
        vector<int> small(4); // @11
        vector<int> large(4); // @12
        fill(small.begin(), small.end(), 1000000000); // @13
        fill(large.begin(), large.end(), -1000000000); // @14
        for (int i = 0; i < n; ++i) { // @15
            int x = nums[i]; // @16
            int y = nums[i]; // @17
            for (int j = 0; j < 4; ++j) { // @18
                if (x < small[j]) { // @19
                    int old = small[j]; // @20
                    small[j] = x; // @21
                    x = old; // @22
                }
                if (y > large[j]) { // @24
                    int old = large[j]; // @25
                    large[j] = y; // @26
                    y = old; // @27
                }
            }
            int span = large[0] - small[0]; // @30
        }
        for (int k = 0; k <= 3; ++k) { // @32
            int gap = large[3 - k] - small[k]; // @33
            best = min(best, gap); // @34
        }
        return best; // @36
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,-1000000000,1000000000);
return s.minDifference(a);
