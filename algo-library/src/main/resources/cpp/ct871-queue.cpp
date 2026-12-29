class Solution {
public:
    int maxCandies(vector<int>& status, vector<int>& candies, vector<vector<int>>& keys, vector<vector<int>>& boxes, vector<int>& initial) { // @5
        int n = int(status.size()); // @6
        vector<int> have(n); // @7
        vector<int> unlocked = status; // @8
        vector<int> used(n); // @9
        int ans = 0; // @10
        for (int x : initial) { // @11
            have[x] = 1; // @12
        }
        deque<int> q; // @14
        for (int i = 0; i < n; ++i) { // @15
            if (have[i] == 1 && unlocked[i] == 1 && used[i] == 0) { // @16
                used[i] = 1; // @17
                q.push_back(i); // @18
            }
        }
        while (!q.empty()) { // @21
            int u = q.front(); q.pop_front(); // @22
            ans += candies[u]; // @23
            for (auto& p : keys) { // @24
                if (p[0] == u) { // @25
                    unlocked[p[1]] = 1; // @26
                }
            }
            for (auto& p : boxes) { // @29
                if (p[0] == u) { // @30
                    have[p[1]] = 1; // @31
                }
            }
            for (int i = 0; i < n; ++i) { // @34
                if (have[i] == 1 && unlocked[i] == 1 && used[i] == 0) { // @35
                    used[i] = 1; // @36
                    q.push_back(i); // @37
                }
            }
        }
        return ans; // @41
    }
};
%%
auto s0=in.ints();
in.check(int(s0.size())>=1 && int(s0.size())<=10,"数据尺寸无效。");
for(int x:s0) in.range(x,0,1);
auto c=in.ints();
in.check(int(c.size())>=1 && int(c.size())<=10,"数据尺寸无效。");
for(int x:c) in.range(x,1,1000);
auto k=in.grid();
in.check(int(k.size())>=0 && int(k.size())<=24 && (int(k.size())==0 || int(k[0].size())==2),"数据尺寸无效。");
for(auto& row:k) for(int x:row) in.range(x,0,9);

auto b=in.grid();
in.check(int(b.size())>=0 && int(b.size())<=10 && (int(b.size())==0 || int(b[0].size())==2),"数据尺寸无效。");
for(auto& row:b) for(int x:row) in.range(x,0,9);

auto start=in.ints();
in.check(int(start.size())>=0 && int(start.size())<=10,"数据尺寸无效。");
for(int x:start) in.range(x,0,9);
in.check(int(s0.size()) == int(c.size()),"状态与糖果数不匹配。");
int n=int(c.size());vector<int> cnt(n);
for(int x:start)in.range(x,0,n-1);
for(auto& g:{k,b})for(auto& p:g)for(int x:p)in.range(x,0,n-1);
for(auto& p:b)in.check(p[0]!=p[1] && ++cnt[p[1]]==1,"包含关系无效。");
return s.maxCandies(s0,c,k,b,start);
