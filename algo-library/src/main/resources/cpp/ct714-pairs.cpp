class Solution {
public:
    int totalHammingDistance(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            for (int j = i + 1; j < n; ++j) { // @9
                int diff = nums[i] ^ nums[j]; // @10
                while (diff != 0) { // @11
                    diff &= diff - 1; // @12
                    ++total; // @13
                }
            }
        }
        return total; // @17
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,0,1000000000);
return s.totalHammingDistance(a);
