class Solution {
public:
    int numSubarraysWithSum(const vector<int>& nums, int goal) { // @5
        int n = int(nums.size()); // @6
        int lo = 0; // @7
        int hi = 0; // @8
        int a = 0; // @9
        int b = 0; // @10
        int total = 0; // @11
        for (int r = 0; r < n; ++r) { // @12
            a += nums[r]; // @13
            b += nums[r]; // @14
            while (lo <= r && a > goal) { // @15
                a -= nums[lo]; // @16
                ++lo; // @17
            }
            while (hi <= r && b >= goal) { // @19
                b -= nums[hi]; // @20
                ++hi; // @21
            }
            total += hi - lo; // @23
        }
        return total; // @25
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,0,1);
int b=in.range(in.num(),0,100);
in.range(b,0,int(a.size()));
return s.numSubarraysWithSum(a, b);
