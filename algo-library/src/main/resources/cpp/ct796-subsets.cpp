class Solution {
public:
    int minNumberOfSemesters(int n, vector<vector<int>>& relations, int k) { // @5
        int size = 1 << n; // @6
        vector<int> need(n); // @7
        for (auto& p : relations) { // @8
            need[p[1] - 1] |= 1 << (p[0] - 1); // @9
        }
        vector<int> dp(size); // @11
        fill(dp.begin(), dp.end(), n + 1); // @12
        dp[0] = 0; // @13
        for (int state = 0; state < size; ++state) { // @14
            if (dp[state] <= n) { // @15
                int free = 0; // @16
                for (int i = 0; i < n; ++i) { // @17
                    if ((state & (1 << i)) == 0 && (state & need[i]) == need[i]) { // @18
                        free |= 1 << i; // @19
                    }
                }
                int take = free; // @22
                while (take > 0) { // @23
                    int count = __builtin_popcount(take); // @24
                    if (count <= k) { // @25
                        int dest = state | take; // @26
                        dp[dest] = min(dp[dest], dp[state] + 1); // @27
                    }
                    take = (take - 1) & free; // @29
                }
            }
        }
        if (dp[size - 1] <= n) { // @33
            return dp[size - 1]; // @34
        }
        return -1; // @36
    }
};
%%
int n=in.range(in.num(),1,6);
auto e=in.grid();
in.check(int(e.size())>=0 && int(e.size())<=18 && (int(e.size())==0 || int(e[0].size())==2),"数据尺寸无效。");
for(auto& row:e) for(int x:row) in.range(x,1,n);

int k=in.range(in.num(),1,n);
return s.minNumberOfSemesters(n,e,k);
