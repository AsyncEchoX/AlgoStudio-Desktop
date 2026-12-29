class Solution {
public:
    int videoStitching(const vector<vector<int>>& clips, int time) { // @5
        int inf = int(clips.size()) + 1; // @6
        vector<int> dp(time + 1); // @7
        for (int i = 1; i <= time; ++i) { // @8
            dp[i] = inf; // @9
            for (const auto& clip : clips) { // @10
                if (clip[0] < i && clip[1] >= i) { // @11
                    dp[i] = min(dp[i], dp[clip[0]] + 1); // @12
                }
            }
        }
        return dp[time] == inf ? -1 : dp[time]; // @16
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,24);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,0,40);
for(const auto& row:a) in.check(row[0]<=row[1],"起点不能晚于终点。");
int k=in.range(in.num(),1,40);
return s.videoStitching(a, k);
