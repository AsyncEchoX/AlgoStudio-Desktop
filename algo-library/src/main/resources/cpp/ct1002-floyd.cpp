class Solution {
public:
    vector<bool> checkIfPrerequisite(int n, vector<vector<int>>& edges, vector<vector<int>>& queries) { // @5
        int m = int(edges.size()); // @6
        vector<vector<int>> reach(n, vector<int>(n)); // @7
        for (int e = 0; e < m; ++e) { // @8
            int a = edges[e][0]; // @9
            int b = edges[e][1]; // @10
            reach[a][b] = 1; // @11
        }
        for (int k = 0; k < n; ++k) { // @13
            for (int i = 0; i < n; ++i) { // @14
                if (reach[i][k] == 1) { // @15
                    for (int j = 0; j < n; ++j) { // @16
                        if (reach[k][j] == 1) { // @17
                            reach[i][j] = 1; // @18
                        }
                    }
                }
            }
        }
        vector<bool> out; // @24
        for (auto& pair : queries) { // @25
            int source = pair[0]; // @26
            int target = pair[1]; // @27
            out.push_back(reach[source][target] == 1); // @28
        }
        return out; // @30
    }
};
%%
int n=in.range(in.num(),2,10);
auto edges=in.grid();
in.check(int(edges.size())>=0 && int(edges.size())<=24 && (int(edges.size())==0 || int(edges[0].size())==2),"数据尺寸无效。");
for(auto& row:edges) for(int x:row) in.range(x,0,n-1);

auto queries=in.grid();
in.check(int(queries.size())>=0 && int(queries.size())<=12 && (int(queries.size())==0 || int(queries[0].size())==2),"数据尺寸无效。");
for(auto& row:queries) for(int x:row) in.range(x,0,n-1);

return s.checkIfPrerequisite(n,edges,queries);
