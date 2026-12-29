class Solution {
public:
    bool hasPath(vector<vector<int>>& maze, vector<int>& start, vector<int>& end) { // @5
        int m = int(maze.size()); // @6
        int n = int(maze[0].size()); // @7
        int size = m * n; // @8
        int source = start[0] * n + start[1]; // @9
        int goal = end[0] * n + end[1]; // @10
        vector<int> delta = {-1, 0, 1, 0, -1}; // @11
        vector<int> seen(size); // @12
        deque<int> q; // @13
        q.push_back(source); // @14
        seen[source] = 1; // @15
        while (!q.empty()) { // @16
            int id = q.front(); q.pop_front(); // @17
            if (id == goal) { // @18
                return true; // @19
            }
            int r = id / n; // @21
            int c = id % n; // @22
            for (int d = 0; d < 4; ++d) { // @23
                int u = r; // @24
                int v = c; // @25
                for (int moved = 0; moved < max(m, n); ++moved) { // @26
                    int a = u + delta[d]; // @27
                    int b = v + delta[d + 1]; // @28
                    bool blocked = a < 0 || a >= m || b < 0 || b >= n || maze[a][b] == 1; // @29
                    if (blocked) { // @30
                        break; // @31
                    }
                    u = a; // @33
                    v = b; // @34
                }
                int to = u * n + v; // @36
                if (seen[to] == 0) { // @37
                    seen[to] = 1; // @38
                    q.push_back(to); // @39
                }
            }
        }
        return false; // @43
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 5 && a[0].size() <= 5, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
auto b=in.ints(), e=in.ints(); for(auto t:{b,e}) in.check(t.size()==2 && t[0]>=0 && t[0]<int(a.size()) && t[1]>=0 && t[1]<int(a[0].size()) && a[t[0]][t[1]]==0,"端点必须是空地。");
return s.hasPath(a, b, e);
