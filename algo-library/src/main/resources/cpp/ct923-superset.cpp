class Solution {
public:
    int countTriplets(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int limit = 1; // @7
        for (int v : nums) { // @8
            while (limit <= v) { // @9
                limit *= 2; // @10
            }
        }
        vector<int> sup(limit); // @13
        for (int i = 0; i < n; ++i) { // @14
            ++sup[nums[i]]; // @15
        }
        int bit = 1; // @17
        while (bit < limit) { // @18
            for (int mask = 0; mask < limit; ++mask) { // @19
                if ((mask & bit) == 0) { // @20
                    sup[mask] += sup[mask | bit]; // @21
                }
            }
            int covered = sup[0]; // @24
            bit *= 2; // @25
        }
        long long even = 0; // @27
        long long odd = 0; // @28
        for (int mask = 0; mask < limit; ++mask) { // @29
            long long c = sup[mask]; // @30
            long long ways = c * c * c; // @31
            if (popcount(unsigned(mask)) % 2 == 0) { // @32
                even += ways; // @33
            } else { // @34
                odd += ways; // @35
            }
        }
        return int(even - odd); // @38
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,0,65535);
return s.countTriplets(a);
