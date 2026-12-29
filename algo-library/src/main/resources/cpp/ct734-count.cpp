class Solution {
public:
    int numberOfSubarrays(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        vector<int> freq(n + 1); // @7
        freq[0] = 1; // @8
        int odd = 0; // @9
        int total = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            odd += nums[i] % 2; // @12
            if (odd >= k) { // @13
                total += freq[odd - k]; // @14
            }
            ++freq[odd]; // @16
        }
        return total; // @18
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000000);
int b=in.range(in.num(),1,64);
in.range(b,1,int(a.size()));
return s.numberOfSubarrays(a, b);
