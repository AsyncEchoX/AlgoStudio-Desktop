class Solution {
public:
    int bestSeqAtIndex(const vector<int>& height, const vector<int>& weight) { // @5
        int n = int(height.size()); // @6
        vector<int> order(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            order[i] = i; // @9
        }
        stable_sort(order.begin(), order.end(), [&](int a, int b) { return height[a] < height[b]; }); // @11
        vector<int> dp(n); // @12
        int best = 0; // @13
        for (int p = 0; p < n; ++p) { // @14
            int i = order[p]; // @15
            dp[p] = 1; // @16
            for (int q = 0; q < p; ++q) { // @17
                int j = order[q]; // @18
                bool fits = height[j] < height[i] && weight[j] < weight[i]; // @19
                if (fits) { // @20
                    dp[p] = max(dp[p], dp[q] + 1); // @21
                }
            }
            best = max(best, dp[p]); // @24
        }
        return best; // @26
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,40);
for(int z:a) in.range(z,1,1000000);
auto b=in.ints(); in.range(int(b.size()),1,40);
for(int z:b) in.range(z,1,1000000);
in.check(a.size()==b.size(),"身高和体重必须等长。");
return s.bestSeqAtIndex(a, b);
