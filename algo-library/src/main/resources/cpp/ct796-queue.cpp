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
        deque<int> q; // @14
        q.push_back(0); // @15
        while (!q.empty()) { // @16
            int state = q.front(); q.pop_front(); // @17
            if (state == size - 1) { // @18
                return dp[state]; // @19
            }
            int free = 0; // @21
            for (int i = 0; i < n; ++i) { // @22
                if ((state & (1 << i)) == 0 && (state & need[i]) == need[i]) { // @23
                    free |= 1 << i; // @24
                }
            }
            int goal = min(k, __builtin_popcount(free)); // @27
            int take = free; // @28
            while (take > 0) { // @29
                int count = __builtin_popcount(take); // @30
                if (count == goal) { // @31
                    int dest = state | take; // @32
                    if (dp[dest] > n) { // @33
                        dp[dest] = dp[state] + 1; // @34
                        q.push_back(dest); // @35
                    }
                }
                take = (take - 1) & free; // @38
            }
        }
        return -1; // @41
    }
};
%%
int n=in.range(in.num(),1,6);
auto e=in.grid();
in.check(int(e.size())>=0 && int(e.size())<=18 && (int(e.size())==0 || int(e[0].size())==2),"数据尺寸无效。");
for(auto& row:e) for(int x:row) in.range(x,1,n);

int k=in.range(in.num(),1,n);
return s.minNumberOfSemesters(n,e,k);
