class Solution {
public:
    int shortestPathLength(int n, vector<vector<int>>& edges) { // @5
        int size = 1 << n; // @6
        vector<vector<int>> d(n, vector<int>(n)); // @7
        for (auto& e : edges) { // @8
            int a = e[0]; // @9
            int b = e[1]; // @10
            if (a != b) { // @11
                d[a][b] = 1; // @12
                d[b][a] = 1; // @13
            }
        }
        vector<vector<int>> dist(size, vector<int>(n)); // @16
        deque<int> q; // @17
        for (int i = 0; i < n; ++i) { // @18
            dist[1 << i][i] = 1; // @19
            q.push_back((1 << i) * n + i); // @20
        }
        while (!q.empty()) { // @22
            int id = q.front(); q.pop_front(); // @23
            int seen = id / n; // @24
            int v = id % n; // @25
            int steps = dist[seen][v] - 1; // @26
            if (seen == size - 1) { // @27
                return steps; // @28
            }
            for (int u = 0; u < n; ++u) { // @30
                if (d[v][u] == 1) { // @31
                    int next = seen | (1 << u); // @32
                    if (dist[next][u] == 0) { // @33
                        dist[next][u] = steps + 2; // @34
                        q.push_back(next * n + u); // @35
                    }
                }
            }
        }
        return -1; // @40
    }
};
%%
int n=in.range(in.num(),1,6);
auto e=in.grid();
in.check(int(e.size())>=0 && int(e.size())<=18 && (int(e.size())==0 || int(e[0].size())==2),"数据尺寸无效。");
for(auto& row:e) for(int x:row) in.range(x,0,n-1);

return s.shortestPathLength(n,e);
