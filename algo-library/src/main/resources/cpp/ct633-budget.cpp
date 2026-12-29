class Solution {
public:
    int furthestBuilding(vector<int>& heights, int bricks, int ladders) { // @5
        int n = int(heights.size()); // @6
        vector<int> dp(ladders + 1); // @7
        for (int i = 0; i < n - 1; ++i) { // @8
            int gap = heights[i + 1] - heights[i]; // @9
            if (gap > 0) { // @10
                for (int j = ladders; j > 0; --j) { // @11
                    dp[j] = min(dp[j] + gap, dp[j - 1]); // @12
                }
                dp[0] += gap; // @14
                if (dp[ladders] > bricks) { // @15
                    return i; // @16
                }
            }
        }
        return n - 1; // @20
    }
};
%%
auto a=in.ints();
in.check(!a.empty() && a.size()<=18,"建筑数无效。");
for(int x:a) in.range(x,1,100);
int b=in.range(in.num(),0,1000), k=in.range(in.num(),0,18);
return s.furthestBuilding(a,b,k);
