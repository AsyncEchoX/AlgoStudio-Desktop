class Solution {
public:
    int minCost(const vector<int>& houses, const vector<vector<int>>& cost, int m, int n, int target) { // @5
        int inf = 1000000000; // @6
        vector<vector<int>> prev(m + 1, vector<int>(n + 1)); // @7
        for (int i = 0; i <= m; ++i) { // @8
            fill(prev[i].begin(), prev[i].end(), inf); // @9
        }
        prev[0][0] = 0; // @11
        for (int g = 1; g <= target; ++g) { // @12
            vector<vector<int>> cur(m + 1, vector<int>(n + 1)); // @13
            for (int i = 0; i <= m; ++i) { // @14
                fill(cur[i].begin(), cur[i].end(), inf); // @15
            }
            for (int end = g; end <= m; ++end) { // @17
                for (int color = 1; color <= n; ++color) { // @18
                    int pay = 0; // @19
                    for (int start = end - 1; start >= g - 1; --start) { // @20
                        if (houses[start] != 0 && houses[start] != color) { // @21
                            break; // @22
                        }
                        if (houses[start] == 0) { // @24
                            pay += cost[start][color - 1]; // @25
                        }
                        for (int old = 0; old <= n; ++old) { // @27
                            if (old != color && prev[start][old] < inf) { // @28
                                cur[end][color] = min(cur[end][color], prev[start][old] + pay); // @29
                            }
                        }
                    }
                }
            }
            prev = cur; // @35
        }
        int best = inf; // @37
        for (int color = 1; color <= n; ++color) { // @38
            best = min(best, prev[m][color]); // @39
        }
        return best == inf ? -1 : best; // @41
    }
};
%%
auto h=in.ints();
int m=in.range(int(h.size()),1,12);
auto c=in.grid();
in.range(int(c.size()),m,m);
int n=in.range(int(c[0].size()),1,6);
for(int x:h) in.range(x,0,n);
for(auto& row:c) for(int v:row) in.range(v,1,10000);
return s.minCost(h,c,m,n,in.range(in.num(),1,m));
