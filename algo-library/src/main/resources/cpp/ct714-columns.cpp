class Solution {
public:
    int totalHammingDistance(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        for (int bit = 0; bit < 30; ++bit) { // @8
            int ones = 0; // @9
            for (int i = 0; i < n; ++i) { // @10
                ones += (nums[i] >> bit) & 1; // @11
            }
            int zeros = n - ones; // @13
            total += ones * zeros; // @14
        }
        return total; // @16
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,0,1000000000);
return s.totalHammingDistance(a);
