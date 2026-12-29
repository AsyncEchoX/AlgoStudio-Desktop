class Solution {
public:
    vector<vector<int>> findCriticalAndPseudoCriticalEdges(int n, vector<vector<int>>& edges) { // @5
        int m = int(edges.size()); // @6
        vector<int> critical; // @7
        vector<int> optional; // @8
        long long inf = 100000000000LL; // @9
        vector<int> order(m); // @10
        for (int i = 0; i < m; ++i) { // @11
            order[i] = i; // @12
        }
        stable_sort(order.begin(), order.end(), [&](int a, int b) { return edges[a][2] < edges[b][2]; }); // @14
        long long base = 0; // @15
        vector<long long> avoid(m); // @16
        vector<long long> force(m); // @17
        for (int trial = 0; trial < 2 * m + 1; ++trial) { // @18
            int ban = trial <= m ? trial - 1 : -1; // @19
            int fix = trial > m ? trial - m - 1 : -1; // @20
            vector<int> parent(n); // @21
            for (int i = 0; i < n; ++i) { // @22
                parent[i] = i; // @23
            }
            int used = 0; // @25
            long long cost = 0; // @26
            if (fix >= 0) { // @27
                parent[edges[fix][0]] = edges[fix][1]; // @28
                used = 1; // @29
                cost = edges[fix][2]; // @30
            }
            for (int id : order) { // @32
                if (id != ban && id != fix) { // @33
                    int u = edges[id][0]; // @34
                    while (parent[u] != u) { // @35
                        u = parent[u]; // @36
                    }
                    int v = edges[id][1]; // @38
                    while (parent[v] != v) { // @39
                        v = parent[v]; // @40
                    }
                    if (u != v) { // @42
                        parent[u] = v; // @43
                        used += 1; // @44
                        cost += edges[id][2]; // @45
                    }
                }
            }
            if (used != n - 1) { // @49
                cost = inf; // @50
            }
            if (trial == 0) { // @52
                base = cost; // @53
            }
            else { // @55
                if (ban >= 0) { // @56
                    avoid[ban] = cost; // @57
                }
                else { // @59
                    force[fix] = cost; // @60
                }
            }
        }
        for (int i = 0; i < m; ++i) { // @64
            if (avoid[i] > base) { // @65
                critical.push_back(i); // @66
            }
            else { // @68
                if (force[i] == base) { // @69
                    optional.push_back(i); // @70
                }
            }
        }
        return {critical, optional}; // @74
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
