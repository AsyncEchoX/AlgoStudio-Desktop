class Solution {
public:
    int domino(int m, int n, vector<vector<int>>& broken) { // @5
        int size = m * n; // @6
        vector<int> bad(size); // @7
        for (auto& p : broken) { // @8
            bad[p[0] * n + p[1]] = 1; // @9
        }
        vector<int> delta = {-1, 0, 1, 0, -1}; // @11
        vector<int> mate(size); // @12
        int ans = 0; // @13
        for (int s = 0; s < size; ++s) { // @14
            if (bad[s] == 0 && (s / n + s % n) % 2 == 0) { // @15
                vector<int> prev(size); // @16
                int free = -1; // @17
                deque<int> q; // @18
                q.push_back(s); // @19
                while (!q.empty() && free < 0) { // @20
                    int u = q.front(); q.pop_front(); // @21
                    for (int d = 0; d < 4; ++d) { // @22
                        int r = u / n + delta[d]; // @23
                        int c = u % n + delta[d + 1]; // @24
                        if (r >= 0 && r < m && c >= 0 && c < n) { // @25
                            int v = r * n + c; // @26
                            if (bad[v] == 0 && prev[v] == 0) { // @27
                                prev[v] = u + 1; // @28
                                if (mate[v] == 0) { // @29
                                    free = v; // @30
                                    break; // @31
                                }
                                q.push_back(mate[v] - 1); // @33
                            }
                        }
                    }
                }
                if (free >= 0) { // @38
                    while (free >= 0) { // @39
                        int u = prev[free] - 1; // @40
                        int old = mate[u] - 1; // @41
                        mate[u] = free + 1; // @42
                        mate[free] = u + 1; // @43
                        free = old; // @44
                    }
                    ans += 1; // @46
                }
            }
        }
        return ans; // @50
    }
};
%%
int m=in.range(in.num(),1,6);
int n=in.range(in.num(),1,6);
auto b=in.grid();
in.check(int(b.size())>=0 && int(b.size())<=36 && (int(b.size())==0 || int(b[0].size())==2),"数据尺寸无效。");
for(auto& row:b) for(int x:row) in.range(x,0,5);

set<int> seen;for(auto& p:b)in.check(p[0]<m&&p[1]<n&&seen.insert(p[0]*n+p[1]).second,"坐标越界或重复。");
return s.domino(m,n,b);
