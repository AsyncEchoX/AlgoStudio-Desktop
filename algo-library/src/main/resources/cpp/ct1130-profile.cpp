class Solution {
public:
    int domino(int m, int n, vector<vector<int>>& broken) { // @5
        int size = m * n; // @6
        vector<int> bad(size); // @7
        for (auto& p : broken) { // @8
            bad[p[0] * n + p[1]] = 1; // @9
        }
        int states = 1 << n; // @11
        vector<int> dp(states); // @12
        for (int i = 1; i < states; ++i) { // @13
            dp[i] = -1; // @14
        }
        for (int pos = 0; pos < size; ++pos) { // @16
            vector<int> next(states); // @17
            fill(next.begin(),next.end(),-1); // @18
            for (int mask = 0; mask < states; ++mask) { // @19
                if (dp[mask] >= 0) { // @20
                    int rest = mask >> 1; // @21
                    next[rest] = max(next[rest], dp[mask]); // @22
                    if (bad[pos] == 0 && (mask & 1) == 0) { // @23
                        if (pos % n + 1 < n && bad[pos + 1] == 0 && (mask & 2) == 0) { // @24
                            int h = rest | 1; // @25
                            next[h] = max(next[h], dp[mask] + 1); // @26
                        }
                        if (pos + n < size && bad[pos + n] == 0) { // @28
                            int v = rest | (1 << (n - 1)); // @29
                            next[v] = max(next[v], dp[mask] + 1); // @30
                        }
                    }
                }
            }
            dp.swap(next); // @35
        }
        return dp[0]; // @37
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
