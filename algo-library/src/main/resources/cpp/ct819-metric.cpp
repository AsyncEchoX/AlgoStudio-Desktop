class Solution {
public:
    int shortestPathLength(int n, vector<vector<int>>& edges) { // @5
        int size = 1 << n; // @6
        vector<vector<int>> d(n, vector<int>(n)); // @7
        for (int i = 0; i < n; ++i) { // @8
            for (int j = 0; j < n; ++j) { // @9
                d[i][j] = i == j ? 0 : 1000; // @10
            }
        }
        for (auto& e : edges) { // @13
            int a = e[0]; // @14
            int b = e[1]; // @15
            if (a != b) { // @16
                d[a][b] = 1; // @17
                d[b][a] = 1; // @18
            }
        }
        for (int k = 0; k < n; ++k) { // @21
            for (int i = 0; i < n; ++i) { // @22
                for (int j = 0; j < n; ++j) { // @23
                    d[i][j] = min(d[i][j], d[i][k] + d[k][j]); // @24
                }
            }
        }
        vector<vector<int>> cost(size, vector<int>(n)); // @28
        for (int s = 0; s < size; ++s) { // @29
            for (int x = 0; x < n; ++x) { // @30
                cost[s][x] = s == (1 << x) ? 0 : 1000; // @31
            }
        }
        for (int mask = 1; mask < size; ++mask) { // @34
            for (int v = 0; v < n; ++v) { // @35
                if (cost[mask][v] < 1000) { // @36
                    for (int u = 0; u < n; ++u) { // @37
                        if ((mask & (1 << u)) == 0) { // @38
                            int next = mask | (1 << u); // @39
                            int alt = cost[mask][v] + d[v][u]; // @40
                            cost[next][u] = min(cost[next][u], alt); // @41
                        }
                    }
                }
            }
        }
        int best = 1000; // @47
        for (int x = 0; x < n; ++x) { // @48
            best = min(best, cost[size - 1][x]); // @49
        }
        if (best < 1000) { // @51
            return best; // @52
        }
        return -1; // @54
    }
};
%%
int n=in.range(in.num(),1,6);
auto e=in.grid();
in.check(int(e.size())>=0 && int(e.size())<=18 && (int(e.size())==0 || int(e[0].size())==2),"数据尺寸无效。");
for(auto& row:e) for(int x:row) in.range(x,0,n-1);

return s.shortestPathLength(n,e);
