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
        int left = 0; // @16
        int right = n - 1; // @17
        while (left <= right) { // @18
            if (a[left] + a[right] <= target) { // @19
                total = (total + power[right - left]) % mod; // @20
                ++left; // @21
            } else { // @22
                --right; // @23
            }
        }
        return total; // @26
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,60);
for(int z:a) in.range(z,1,1000000);
int b=in.range(in.num(),1,2000000);
return s.numSubseq(a, b);
