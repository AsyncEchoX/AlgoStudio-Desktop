class Solution {
public:
    int countTriplets(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        unordered_map<int, int> freq; // @7
        for (int i = 0; i < n; ++i) { // @8
            for (int j = 0; j < n; ++j) { // @9
                int mask = nums[i] & nums[j]; // @10
                ++freq[mask]; // @11
            }
        }
        int total = 0; // @14
        for (int i = 0; i < n; ++i) { // @15
            int add = 0; // @16
            for (const auto& [mask, count] : freq) { // @17
                if ((mask & nums[i]) == 0) { // @18
                    add += freq.at(mask); // @19
                }
            }
            total += add; // @22
        }
        return total; // @24
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,0,65535);
return s.countTriplets(a);
