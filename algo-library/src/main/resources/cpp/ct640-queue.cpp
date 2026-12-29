class Solution {
public:
    vector<vector<int>> allPathsSourceTarget(vector<vector<int>>& graph) { // @5
        int n = int(graph.size()); // @6
        vector<vector<int>> out; // @7
        deque<vector<int>> q; // @8
        q.push_back({0}); // @9
        while (!q.empty()) { // @10
            auto path = q.front(); q.pop_front(); // @11
            int u = path.back(); // @12
            if (u == n - 1) { // @13
                out.push_back(path); // @14
            }
            else { // @16
                for (int v : graph[u]) { // @17
                    auto child = path; // @18
                    child.push_back(v); // @19
                    q.push_back(child); // @20
                }
            }
        }
        sort(out.begin(),out.end()); // @24
        return out; // @25
    }
};
%%
auto a=in.grid(); int n=a.size();
in.check(n>=2 && n<=6 && int(a[0].size())==n,"需要方阵。");
vector<vector<int>> g(n); vector<int> d(n);
for(int i=0;i<n;i++) for(int j=0;j<n;j++) if(in.range(a[i][j],0,1)==1){g[i].push_back(j);d[j]++;}
for(int i=0;i<n;i++){int k=0; while(k<n && d[k]!=0) k++; in.check(k<n,"图不能有环。"); d[k]=-1; for(int u:g[k]) d[u]--;}
return s.allPathsSourceTarget(g);
