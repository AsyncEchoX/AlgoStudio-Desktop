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
        bool changed = true; // @14
        while (changed) { // @15
            changed = false; // @16
            for (int u = 0; u < n; ++u) { // @17
                if (have[u] == 1 && unlocked[u] == 1 && used[u] == 0) { // @18
                    used[u] = 1; // @19
                    changed = true; // @20
                    ans += candies[u]; // @21
                    for (auto& p : keys) { // @22
                        if (p[0] == u) { // @23
                            unlocked[p[1]] = 1; // @24
                        }
                    }
                    for (auto& p : boxes) { // @27
                        if (p[0] == u) { // @28
                            have[p[1]] = 1; // @29
                        }
                    }
                }
            }
        }
        return ans; // @35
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
