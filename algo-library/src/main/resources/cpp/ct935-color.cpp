class Solution {
public:
    int minCost(const vector<int>& houses, const vector<vector<int>>& cost, int m, int n, int target) { // @5
        int inf = 1000000000; // @6
        vector<vector<int>> prev(target + 1, vector<int>(n + 1)); // @7
        for (int g = 0; g <= target; ++g) { // @8
            fill(prev[g].begin(), prev[g].end(), inf); // @9
        }
        prev[0][0] = 0; // @11
        for (int i = 0; i < m; ++i) { // @12
            vector<vector<int>> next(target + 1, vector<int>(n + 1)); // @13
            for (int g = 0; g <= target; ++g) { // @14
                fill(next[g].begin(), next[g].end(), inf); // @15
            }
            for (int color = 1; color <= n; ++color) { // @17
                if (houses[i] == 0 || houses[i] == color) { // @18
                    int pay = houses[i] == 0 ? cost[i][color - 1] : 0; // @19
                    for (int g = 0; g <= target; ++g) { // @20
                        for (int old = 0; old <= n; ++old) { // @21
                            int groups = old == color ? g : g + 1; // @22
                            if (groups <= target && prev[g][old] < inf) { // @23
                                next[groups][color] = min(next[groups][color], prev[g][old] + pay); // @24
                            }
                        }
                    }
                }
            }
            prev = next; // @30
        }
        int best = inf; // @32
        for (int color = 1; color <= n; ++color) { // @33
            best = min(best, prev[target][color]); // @34
        }
        return best == inf ? -1 : best; // @36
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
