class Solution {
public:
    int numSubseq(const vector<int>& nums, int target) { // @5
        int n = int(nums.size()); // @6
        vector<int> a = nums; // @7
        sort(a.begin(), a.end()); // @8
        int mod = 1000000007; // @9
        vector<int> power(n + 1); // @10
        power[0] = 1; // @11
        for (int i = 1; i <= n; ++i) { // @12
            power[i] = 2 * power[i - 1] % mod; // @13
        }
        int total = 0; // @15
        for (int r = 0; r < n; ++r) { // @16
            int lo = 0; // @17
            int hi = r + 1; // @18
            while (lo < hi) { // @19
                int mid = (lo + hi) / 2; // @20
                if (a[mid] + a[r] <= target) { // @21
                    lo = mid + 1; // @22
                } else { // @23
                    hi = mid; // @24
                }
            }
            int ways = power[r]; // @27
            if (lo <= r) { // @28
                ways = (ways - power[r - lo] + mod) % mod; // @29
            }
            total = (total + ways) % mod; // @31
        }
        return total; // @33
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,60);
for(int z:a) in.range(z,1,1000000);
int b=in.range(in.num(),1,2000000);
return s.numSubseq(a, b);
