class Solution {
public:
    int minCostToSupplyWater(int n, vector<int>& wells, vector<vector<int>>& pipes) { // @5
        int total = 0; // @6
        vector<array<int,3>> edges; // @7
        vector<int> parent(n + 1); // @8
        vector<int> size(n + 1); // @9
        for (int i = 0; i < n + 1; ++i) { // @10
            parent[i] = i; // @11
            size[i] = 1; // @12
            if (i > 0) { // @13
                edges.push_back({wells[i-1],0,i}); // @14
            }
        }
        for (auto& p : pipes) { // @17
            edges.push_back({p[2],p[0],p[1]}); // @18
        }
        sort(edges.begin(),edges.end()); // @20
        for (auto e : edges) { // @21
            int u = e[1]; // @22
            int v = e[2]; // @23
            while (u != parent[u]) { // @24
                u = parent[u]; // @25
            }
            while (v != parent[v]) { // @27
                v = parent[v]; // @28
            }
            if (u != v) { // @30
                if (size[u] < size[v]) { // @31
                    int tmp = u; // @32
                    u = v; // @33
                    v = tmp; // @34
                }
                parent[v] = u; // @36
                size[u] += size[v]; // @37
                total += e[0]; // @38
            }
        }
        return total; // @41
    }
};
%%
int n=in.range(in.num(),1,12);
auto wells=in.ints();
in.check(int(wells.size())>=1 && int(wells.size())<=12,"数据尺寸无效。");
for(int x:wells) in.range(x,0,100000);
auto pipes=in.grid();
in.check(int(pipes.size())>=0 && int(pipes.size())<=32 && (int(pipes.size())==0 || int(pipes[0].size())==3),"数据尺寸无效。");
for(auto& row:pipes) for(int x:row) in.range(x,0,100000);

in.check(int(wells.size()) == n,"井数应与户数一致。");
for(auto& p:pipes)in.check(p[0]>0&&p[0]<=n&&p[1]>0&&p[1]<=n&&p[0]!=p[1],"管道端点无效。");
return s.minCostToSupplyWater(n,wells,pipes);
