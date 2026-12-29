class Solution {
public:
    int minSubarray(const vector<int>& nums, int p) { // @5
        int n = int(nums.size()); // @6
        long long sum = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            sum += nums[i]; // @9
        }
        int rem = int(sum % p); // @11
        if (rem == 0) { // @12
            return 0; // @13
        }
        unordered_map<int, int> last; // @15
        last[0] = 0; // @16
        int cur = 0; // @17
        int best = n; // @18
        for (int end = 1; end <= n; ++end) { // @19
            cur = (cur + nums[end - 1]) % p; // @20
            int need = (cur - rem + p) % p; // @21
            if (last.count(need)) { // @22
                int start = last.at(need); // @23
                best = min(best, end - start); // @24
            }
            last[cur] = end; // @26
        }
        return best == n ? -1 : best; // @28
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000000000);
int b=in.range(in.num(),1,1000000000);
return s.minSubarray(a, b);
