class Solution {
public:
    bool leadsToDestination(int n, vector<vector<int>>& edges, int source, int destination) { // @5
        int m = int(edges.size()); // @6
        vector<int> remain(n); // @7
        vector<int> safe(n); // @8
        for (int i = 0; i < m; ++i) { // @9
            remain[edges[i][0]] += 1; // @10
        }
        if (remain[destination] > 0) { // @12
            return false; // @13
        }
        deque<int> q; // @15
        safe[destination] = 1; // @16
        q.push_back(destination); // @17
        while (!q.empty()) { // @18
            int v = q.front(); q.pop_front(); // @19
            for (int i = 0; i < m; ++i) { // @20
                if (edges[i][1] == v) { // @21
                    int u = edges[i][0]; // @22
                    remain[u] -= 1; // @23
                    if (remain[u] == 0) { // @24
                        safe[u] = 1; // @25
                        q.push_back(u); // @26
                    }
                }
            }
        }
        return safe[source] == 1; // @31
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
