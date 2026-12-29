class Solution {
public:
    vector<vector<int>> findCriticalAndPseudoCriticalEdges(int n, vector<vector<int>>& edges) { // @5
        int m = int(edges.size()); // @6
        vector<int> critical; // @7
        vector<int> optional; // @8
        long long inf = 100000000000LL; // @9
        long long best = inf; // @10
        int common = 0; // @11
        int either = 0; // @12
        for (int mask = 0; mask < 1 << m; ++mask) { // @13
            if (__builtin_popcount(mask) == n - 1) { // @14
                vector<int> parent(n); // @15
                for (int i = 0; i < n; ++i) { // @16
                    parent[i] = i; // @17
                }
                int used = 0; // @19
                long long cost = 0; // @20
                for (int id = 0; id < m; ++id) { // @21
                    if ((mask & (1 << id)) != 0) { // @22
                        int u = edges[id][0]; // @23
                        while (parent[u] != u) { // @24
                            u = parent[u]; // @25
                        }
                        int v = edges[id][1]; // @27
                        while (parent[v] != v) { // @28
                            v = parent[v]; // @29
                        }
                        if (u != v) { // @31
                            parent[u] = v; // @32
                            used += 1; // @33
                            cost += edges[id][2]; // @34
                        }
                    }
                }
                if (used == n - 1) { // @38
                    if (cost < best) { // @39
                        best = cost; // @40
                        common = mask; // @41
                        either = mask; // @42
                    }
                    if (cost == best) { // @44
                        common &= mask; // @45
                        either |= mask; // @46
                    }
                }
            }
        }
        for (int i = 0; i < m; ++i) { // @51
            if ((common & (1 << i)) != 0) { // @52
                critical.push_back(i); // @53
            }
            else { // @55
                if ((either & (1 << i)) != 0) { // @56
                    optional.push_back(i); // @57
                }
            }
        }
        return {critical, optional}; // @61
    }
};
%%
int n=in.range(in.num(),2,6);
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=9 && (int(a.size())==0 || int(a[0].size())==3),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,2147483647);

vector<bool> seen(n);seen[0]=true;
for(auto& p:a)in.check(p[0]<n && p[1]<n && p[0]!=p[1] && p[2]>0,"无效的边。");
for(int i=0;i<n;i++)for(auto& p:a){bool hit=seen[p[0]]||seen[p[1]];seen[p[0]]=seen[p[1]]=hit;}

for(bool x:seen)in.check(x,"图不连通。");
return s.findCriticalAndPseudoCriticalEdges(n,a);
