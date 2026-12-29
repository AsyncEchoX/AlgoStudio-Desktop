class Solution {
public:
    int shortestDistance(vector<vector<int>>& maze, vector<int>& start, vector<int>& end) { // @5
        int m = int(maze.size()); // @6
        int n = int(maze[0].size()); // @7
        int size = m * n; // @8
        int source = start[0] * n + start[1]; // @9
        int goal = end[0] * n + end[1]; // @10
        vector<int> delta = {-1, 0, 1, 0, -1}; // @11
        vector<int> queued(size); // @12
        vector<int> best(size); // @13
        fill(best.begin(), best.end(), 1000000); // @14
        best[source] = 0; // @15
        deque<int> q; // @16
        q.push_back(source); // @17
        queued[source] = 1; // @18
        while (!q.empty()) { // @19
            int id = q.front(); q.pop_front(); // @20
            queued[id] = 0; // @21
            int r = id / n; // @22
            int c = id % n; // @23
            for (int d = 0; d < 4; ++d) { // @24
                int u = r; // @25
                int v = c; // @26
                for (int moved = 0; moved < max(m, n); ++moved) { // @27
                    int a = u + delta[d]; // @28
                    int b = v + delta[d + 1]; // @29
                    bool blocked = a < 0 || a >= m || b < 0 || b >= n || maze[a][b] == 1; // @30
                    if (blocked) { // @31
                        break; // @32
                    }
                    u = a; // @34
                    v = b; // @35
                }
                int to = u * n + v; // @37
                int cost = abs(u - r) + abs(v - c); // @38
                if (best[id] + cost < best[to]) { // @39
                    best[to] = best[id] + cost; // @40
                    if (queued[to] == 0) { // @41
                        queued[to] = 1; // @42
                        q.push_back(to); // @43
                    }
                }
            }
        }
        if (best[goal] == 1000000) { // @48
            return -1; // @49
        }
        return best[goal]; // @51
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 5 && a[0].size() <= 5, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
auto b=in.ints(), e=in.ints(); for(auto t:{b,e}) in.check(t.size()==2 && t[0]>=0 && t[0]<int(a.size()) && t[1]>=0 && t[1]<int(a[0].size()) && a[t[0]][t[1]]==0,"端点必须是空地。");
return s.shortestDistance(a, b, e);
