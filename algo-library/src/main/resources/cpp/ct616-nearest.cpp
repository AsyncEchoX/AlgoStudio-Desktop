class Solution {
public:
    int shortestDistance(vector<vector<int>>& maze, vector<int>& start, vector<int>& end) { // @5
        int m = int(maze.size()); // @6
        int n = int(maze[0].size()); // @7
        int size = m * n; // @8
        int source = start[0] * n + start[1]; // @9
        int goal = end[0] * n + end[1]; // @10
        vector<int> delta = {-1, 0, 1, 0, -1}; // @11
        vector<int> done(size); // @12
        vector<int> best(size); // @13
        fill(best.begin(), best.end(), 1000000); // @14
        best[source] = 0; // @15
        for (int settled = 0; settled < size; ++settled) { // @16
            int id = -1; // @17
            for (int i = 0; i < size; ++i) { // @18
                if (done[i] == 0 && best[i] < 1000000 && (id < 0 || best[i] < best[id])) { // @19
                    id = i; // @20
                }
            }
            if (id < 0) { // @23
                break; // @24
            }
            done[id] = 1; // @26
            if (id == goal) { // @27
                return best[id]; // @28
            }
            int r = id / n; // @30
            int c = id % n; // @31
            for (int d = 0; d < 4; ++d) { // @32
                int u = r; // @33
                int v = c; // @34
                for (int moved = 0; moved < max(m, n); ++moved) { // @35
                    int a = u + delta[d]; // @36
                    int b = v + delta[d + 1]; // @37
                    bool blocked = a < 0 || a >= m || b < 0 || b >= n || maze[a][b] == 1; // @38
                    if (blocked) { // @39
                        break; // @40
                    }
                    u = a; // @42
                    v = b; // @43
                }
                int to = u * n + v; // @45
                int cost = abs(u - r) + abs(v - c); // @46
                if (best[id] + cost < best[to]) { // @47
                    best[to] = best[id] + cost; // @48
                }
            }
        }
        return -1; // @52
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 5 && a[0].size() <= 5, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
auto b=in.ints(), e=in.ints(); for(auto t:{b,e}) in.check(t.size()==2 && t[0]>=0 && t[0]<int(a.size()) && t[1]>=0 && t[1]<int(a[0].size()) && a[t[0]][t[1]]==0,"端点必须是空地。");
return s.shortestDistance(a, b, e);
