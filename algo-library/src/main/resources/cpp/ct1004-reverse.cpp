class Solution {
public:
    bool findWhetherExistsPath(int n, vector<vector<int>>& graph, int start, int target) { // @5
        int m = int(graph.size()); // @6
        vector<int> ok(n); // @7
        ok[target] = 1; // @8
        for (int round = 1; round < n; ++round) { // @9
            bool changed = false; // @10
            for (int e = 0; e < m; ++e) { // @11
                int a = graph[e][0]; // @12
                int b = graph[e][1]; // @13
                if (ok[a] == 0 && ok[b] == 1) { // @14
                    ok[a] = 1; // @15
                    changed = true; // @16
                }
            }
            if (!changed) { // @19
                break; // @20
            }
        }
        return ok[start] == 1; // @23
    }
};
%%
int n=in.range(in.num(),1,16);
auto graph=in.grid();
in.check(int(graph.size())>=0 && int(graph.size())<=36 && (int(graph.size())==0 || int(graph[0].size())==2),"数据尺寸无效。");
for(auto& row:graph) for(int x:row) in.range(x,0,n-1);

int start=in.range(in.num(),0,n-1);
int target=in.range(in.num(),0,n-1);
return s.findWhetherExistsPath(n,graph,start,target);
