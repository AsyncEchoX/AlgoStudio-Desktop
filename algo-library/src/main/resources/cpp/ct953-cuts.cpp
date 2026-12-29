class Solution {
public:
    int maxSumAfterPartitioning(const vector<int>& arr, int k) { // @5
        int n = int(arr.size()); // @6
        int limit = 1 << (n - 1); // @7
        int best = 0; // @8
        for (int mask = 0; mask < limit; ++mask) { // @9
            int width = 0; // @10
            int peak = 0; // @11
            int sum = 0; // @12
            bool valid = true; // @13
            for (int i = 0; i < n; ++i) { // @14
                ++width; // @15
                if (width > k) { // @16
                    valid = false; // @17
                    break; // @18
                }
                peak = max(peak, arr[i]); // @20
                if (i == n - 1 || (mask & (1 << i)) != 0) { // @21
                    sum += width * peak; // @22
                    width = 0; // @23
                    peak = 0; // @24
                }
            }
            if (valid) { // @27
                best = max(best, sum); // @28
            }
        }
        return best; // @31
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,12);
for(int z:a) in.range(z,0,100000000);
int b=in.range(in.num(),1,12);
in.range(b,1,int(a.size()));
return s.maxSumAfterPartitioning(a, b);
