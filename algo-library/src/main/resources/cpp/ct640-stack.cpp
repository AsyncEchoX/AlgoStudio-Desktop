class Solution {
public:
    vector<vector<int>> allPathsSourceTarget(vector<vector<int>>& graph) { // @5
        int n = int(graph.size()); // @6
        vector<vector<int>> out; // @7
        vector<int> cursor(n); // @8
        vector<int> path{0}; // @9
        while (!path.empty()) { // @10
            int d = int(path.size()) - 1; // @11
            int u = path[d]; // @12
            if (u == n - 1) { // @13
                out.push_back(path); // @14
            }
            if (u == n - 1 || cursor[d] == int(graph[u].size())) { // @16
                path.pop_back(); // @17
            }
            else { // @19
                int v = graph[u][cursor[d]]; // @20
                cursor[d] += 1; // @21
                path.push_back(v); // @22
                cursor[d + 1] = 0; // @23
            }
        }
        return out; // @26
    }
};
%%
auto a=in.grid(); int n=a.size();
in.check(n>=2 && n<=6 && int(a[0].size())==n,"需要方阵。");
vector<vector<int>> g(n); vector<int> d(n);
for(int i=0;i<n;i++) for(int j=0;j<n;j++) if(in.range(a[i][j],0,1)==1){g[i].push_back(j);d[j]++;}
for(int i=0;i<n;i++){int k=0; while(k<n && d[k]!=0) k++; in.check(k<n,"图不能有环。"); d[k]=-1; for(int u:g[k]) d[u]--;}
return s.allPathsSourceTarget(g);
