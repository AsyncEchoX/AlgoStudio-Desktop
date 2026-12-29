class Solution {
public:
    int numOfSubarrays(const vector<int>& nums, int k, int threshold) { // @5
        int n = int(nums.size()); // @6
        long long limit = static_cast<long long>(k) * threshold; // @7
        int total = 0; // @8
        vector<long long> prefix(n + 1); // @9
        for (int i = 0; i < n; ++i) { // @10
            prefix[i + 1] = prefix[i] + nums[i]; // @11
        }
        for (int i = 0; i <= n - k; ++i) { // @13
            long long sum = prefix[i + k] - prefix[i]; // @14
            if (sum >= limit) { // @15
                ++total; // @16
            }
        }
        return total; // @19
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000000000);
int b=in.range(in.num(),1,64);
int c=in.range(in.num(),1,1000000000);
in.range(b,1,int(a.size()));
return s.numOfSubarrays(a, b, c);
