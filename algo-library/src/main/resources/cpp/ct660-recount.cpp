class Solution {
public:
    vector<int> numIslands2(int m, int n, vector<vector<int>>& positions) { // @5
        int turns = int(positions.size()); // @6
        vector<int> out(turns); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        vector<vector<int>> land(m, vector<int>(n)); // @9
        deque<int> q; // @10
        for (int t = 0; t < turns; ++t) { // @11
            land[positions[t][0]][positions[t][1]] = 1; // @12
            vector<vector<int>> seen(m, vector<int>(n)); // @13
            int count = 0; // @14
            for (int i = 0; i < m; ++i) { // @15
                for (int j = 0; j < n; ++j) { // @16
                    if (land[i][j] == 1 && seen[i][j] == 0) { // @17
                        count += 1; // @18
                        seen[i][j] = 1; // @19
                        q.push_back(i * n + j); // @20
                        while (!q.empty()) { // @21
                            int id = q.front(); q.pop_front(); // @22
                            int r = id / n; // @23
                            int c = id % n; // @24
                            for (int d = 0; d < 4; ++d) { // @25
                                int u = r + delta[d]; // @26
                                int v = c + delta[d + 1]; // @27
                                if (u >= 0 && u < m && v >= 0 && v < n) { // @28
                                    if (land[u][v] == 1 && seen[u][v] == 0) { // @29
                                        seen[u][v] = 1; // @30
                                        q.push_back(u * n + v); // @31
                                    }
                                }
                            }
                        }
                    }
                }
            }
            out[t] = count; // @39
        }
        return out; // @41
    }
};
%%
int m=in.range(in.num(),1,5), n=in.range(in.num(),1,5);
auto a=in.grid();
in.check(!a.empty() && a.size()<=12 && a[0].size()==2,"需要坐标对。");
for(auto p:a){in.range(p[0],0,m-1);in.range(p[1],0,n-1);}
return s.numIslands2(m,n,a);
