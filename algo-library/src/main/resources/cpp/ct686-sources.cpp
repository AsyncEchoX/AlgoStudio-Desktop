class Solution {
public:
    int findTheCity(int n, vector<vector<int>>& edges, int threshold) { // @5
        int fewest = n; // @6
        int answer = -1; // @7
        vector<vector<int>> road(n, vector<int>(n)); // @8
        for (int i = 0; i < n; ++i) { // @9
            fill(road[i].begin(),road[i].end(),10000); // @10
            road[i][i] = 0; // @11
        }
        for (const auto& e : edges) { // @13
            road[e[0]][e[1]] = e[2]; // @14
            road[e[1]][e[0]] = e[2]; // @15
        }
        for (int src = 0; src < n; ++src) { // @17
            auto dist = road[src]; // @18
            vector<int> done(n); // @19
            for (int settled = 0; settled < n; ++settled) { // @20
                int u = -1; // @21
                for (int i = 0; i < n; ++i) { // @22
                    if (done[i] == 0 && dist[i] <= threshold && (u < 0 || dist[i] < dist[u])) { // @23
                        u = i; // @24
                    }
                }
                if (u < 0) { // @27
                    break; // @28
                }
                done[u] = 1; // @30
                for (int v = 0; v < n; ++v) { // @31
                    dist[v] = min(dist[v], dist[u] + road[u][v]); // @32
                }
            }
            int count = 0; // @35
            for (int j = 0; j < n; ++j) { // @36
                if (j != src && dist[j] <= threshold) { // @37
                    count += 1; // @38
                }
            }
            if (count <= fewest) { // @41
                fewest = count; // @42
                answer = src; // @43
            }
        }
        return answer; // @46
    }
};
%%
int n=in.range(in.num(),2,7);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=16 && (int(a.size())==0 || int(a[0].size())==3),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,100);

int threshold=in.range(in.num(),1,500);
set<int> seen;
for(auto p:a){int i=min(p[0],p[1]),j=max(p[0],p[1]);in.check(i<j && j<n+0 && p[2]>0 && seen.insert(i*10+j).second,"边无效。");}



return s.findTheCity(n,a,threshold);
