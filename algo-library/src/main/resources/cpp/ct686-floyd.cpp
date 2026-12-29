class Solution {
public:
    int findTheCity(int n, vector<vector<int>>& edges, int threshold) { // @5
        int fewest = n; // @6
        int answer = -1; // @7
        vector<vector<int>> dist(n, vector<int>(n)); // @8
        for (int i = 0; i < n; ++i) { // @9
            fill(dist[i].begin(),dist[i].end(),10000); // @10
            dist[i][i] = 0; // @11
        }
        for (const auto& e : edges) { // @13
            dist[e[0]][e[1]] = e[2]; // @14
            dist[e[1]][e[0]] = e[2]; // @15
        }
        for (int k = 0; k < n; ++k) { // @17
            for (int i = 0; i < n; ++i) { // @18
                for (int j = 0; j < n; ++j) { // @19
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]); // @20
                }
            }
        }
        for (int src = 0; src < n; ++src) { // @24
            int count = 0; // @25
            for (int j = 0; j < n; ++j) { // @26
                if (j != src && dist[src][j] <= threshold) { // @27
                    count += 1; // @28
                }
            }
            if (count <= fewest) { // @31
                fewest = count; // @32
                answer = src; // @33
            }
        }
        return answer; // @36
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
