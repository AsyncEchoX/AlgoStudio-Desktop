class Solution {
public:
    bool isGoodArray(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int g = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            int x = nums[i]; // @9
            while (x != 0) { // @10
                int r = g % x; // @11
                g = x; // @12
                x = r; // @13
            }
            if (g == 1) { // @15
                return true; // @16
            }
        }
        return false; // @19
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000000000);
return s.isGoodArray(a);
