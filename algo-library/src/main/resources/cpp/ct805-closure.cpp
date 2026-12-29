class Solution {
public:
    bool leadsToDestination(int n, vector<vector<int>>& edges, int source, int destination) { // @5
        int m = int(edges.size()); // @6
        vector<vector<int>> reach(n, vector<int>(n)); // @7
        vector<int> out(n); // @8
        for (int i = 0; i < m; ++i) { // @9
            int u = edges[i][0]; // @10
            int v = edges[i][1]; // @11
            reach[u][v] = 1; // @12
            out[u] = 1; // @13
        }
        for (int mid = 0; mid < n; ++mid) { // @15
            for (int a = 0; a < n; ++a) { // @16
                for (int b = 0; b < n; ++b) { // @17
                    if (reach[a][mid] == 1 && reach[mid][b] == 1) { // @18
                        reach[a][b] = 1; // @19
                    }
                }
            }
        }
        for (int x = 0; x < n; ++x) { // @24
            if (x == source || reach[source][x] == 1) { // @25
                if (reach[x][x] == 1) { // @26
                    return false; // @27
                }
                if (out[x] == 0 && x != destination) { // @29
                    return false; // @30
                }
            }
        }
        return true; // @34
    }
};
%%
int n=in.range(in.num(),1,9);
auto e=in.grid();
in.check(int(e.size())>=0 && int(e.size())<=24 && (int(e.size())==0 || int(e[0].size())==2),"数据尺寸无效。");
for(auto& row:e) for(int x:row) in.range(x,0,n-1);

int a=in.range(in.num(),0,n-1);
int b=in.range(in.num(),0,n-1);
return s.leadsToDestination(n,e,a,b);
