class Solution {
public:
    int numOfSubarrays(const vector<int>& nums, int k, int threshold) { // @5
        int n = int(nums.size()); // @6
        long long limit = static_cast<long long>(k) * threshold; // @7
        int total = 0; // @8
        long long sum = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            sum += nums[i]; // @11
            if (i >= k) { // @12
                sum -= nums[i - k]; // @13
            }
            if (i + 1 >= k) { // @15
                if (sum >= limit) { // @16
                    ++total; // @17
                }
            }
        }
        return total; // @21
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000000000);
int b=in.range(in.num(),1,64);
int c=in.range(in.num(),1,1000000000);
in.range(b,1,int(a.size()));
return s.numOfSubarrays(a, b, c);
