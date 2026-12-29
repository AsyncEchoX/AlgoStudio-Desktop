class Solution {
public:
    int minimalSteps(vector<vector<char>>& maze) { // @5
        int m = int(maze.size()); // @6
        int n = int(maze[0].size()); // @7
        int cells = m * n; // @8
        vector<int> delta = {-1, 0, 1, 0, -1}; // @9
        vector<int> points(3); // @10
        vector<int> bit(cells); // @11
        int k = 0; // @12
        int target = -1; // @13
        for (int r = 0; r < m; ++r) { // @14
            for (int c = 0; c < n; ++c) { // @15
                int id = r * n + c; // @16
                if (maze[r][c] == 'S') { // @17
                    points[0] = id; // @18
                }
                if (maze[r][c] == 'T') { // @20
                    target = id; // @21
                }
                if (maze[r][c] == 'M') { // @23
                    k += 1; // @24
                    points[k] = id; // @25
                    bit[id] = 1 << (k - 1); // @26
                }
            }
        }
        int states = 1 << k; // @30
        deque<int> q; // @31
        vector<int> dist(states * 2 * cells); // @32
        dist[points[0]] = 1; // @33
        q.push_back(points[0]); // @34
        while (!q.empty()) { // @35
            int id = q.front(); q.pop_front(); // @36
            int pos = id % cells; // @37
            int mask = id / cells / 2; // @38
            int carry = id / cells % 2; // @39
            if (pos == target && mask == states - 1) { // @40
                return dist[id] - 1; // @41
            }
            for (int d = 0; d < 4; ++d) { // @43
                int r = pos / n + delta[d]; // @44
                int c = pos % n + delta[d + 1]; // @45
                if (r >= 0 && r < m && c >= 0 && c < n && maze[r][c] != '#') { // @46
                    int to = r * n + c; // @47
                    int held = maze[r][c] == 'O' ? 1 : carry; // @48
                    bool can = held == 1 && bit[to] != 0 && (mask & bit[to]) == 0; // @49
                    int options = can ? 2 : 1; // @50
                    for (int use = 0; use < options; ++use) { // @51
                        int next = use == 1 ? mask | bit[to] : mask; // @52
                        int child = (2 * next + held - use) * cells + to; // @53
                        if (dist[child] == 0) { // @54
                            dist[child] = dist[id] + 1; // @55
                            q.push_back(child); // @56
                        }
                    }
                }
            }
        }
        return -1; // @62
    }
};
%%
auto a=in.chars();
in.check(int(a.size()) >= 1 && int(a.size()) <= 4 && int(a[0].size()) <= 4,"地图尺寸无效。");
vector<int> counts(128);
for(auto& row:a) for(char c:row) {in.check(string("SOMT.#").find(c)!=string::npos,"地图字符无效。"); counts[(unsigned char)c]++;}



in.check(counts[83] == 1,"特殊位置必须各有一个。");
in.check(counts[84] == 1,"特殊位置必须各有一个。");
in.check(counts[77] <= 2,"机关数量过多。");
return s.minimalSteps(a);
