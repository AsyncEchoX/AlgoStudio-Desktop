class Solution {
public:
    int maxSumAfterPartitioning(const vector<int>& arr, int k) { // @5
        int n = int(arr.size()); // @6
        vector<int> dp(n + 1); // @7
        for (int end = 1; end <= n; ++end) { // @8
            int limit = min(end, k); // @9
            int peak = 0; // @10
            for (int width = 1; width <= limit; ++width) { // @11
                int start = end - width; // @12
                peak = max(peak, arr[start]); // @13
                dp[end] = max(dp[end], dp[start] + width * peak); // @14
            }
        }
        return dp[n]; // @17
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,12);
for(int z:a) in.range(z,0,100000000);
int b=in.range(in.num(),1,12);
in.range(b,1,int(a.size()));
return s.maxSumAfterPartitioning(a, b);
