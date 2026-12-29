class Solution {
public:
    int numSubarraysWithSum(const vector<int>& nums, int goal) { // @5
        int n = int(nums.size()); // @6
        vector<int> freq(n + 1); // @7
        freq[0] = 1; // @8
        int sum = 0; // @9
        int total = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            sum += nums[i]; // @12
            if (sum >= goal) { // @13
                total += freq[sum - goal]; // @14
            }
            ++freq[sum]; // @16
        }
        return total; // @18
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,0,1);
int b=in.range(in.num(),0,100);
in.range(b,0,int(a.size()));
return s.numSubarraysWithSum(a, b);
