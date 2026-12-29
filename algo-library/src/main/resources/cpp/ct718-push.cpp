class Solution {
public:
    int minPushBox(vector<vector<char>>& maze) { // @5
        int m = int(maze.size()); // @6
        int n = int(maze[0].size()); // @7
        int cells = m * n; // @8
        vector<int> delta = {-1, 0, 1, 0, -1}; // @9
        int start = -1; // @10
        int initial = -1; // @11
        int target = -1; // @12
        for (int i = 0; i < m; ++i) { // @13
            for (int j = 0; j < n; ++j) { // @14
                if (maze[i][j] == 'S') { // @15
                    start = i * n + j; // @16
                }
                if (maze[i][j] == 'B') { // @18
                    initial = i * n + j; // @19
                }
                if (maze[i][j] == 'T') { // @21
                    target = i * n + j; // @22
                }
            }
        }
        deque<int> q; // @26
        vector<int> dist(cells * cells); // @27
        int source = initial * cells + start; // @28
        dist[source] = 1; // @29
        q.push_back(source); // @30
        while (!q.empty()) { // @31
            int id = q.front(); q.pop_front(); // @32
            int box = id / cells; // @33
            int player = id % cells; // @34
            int steps = dist[id] - 1; // @35
            if (box == target) { // @36
                return steps; // @37
            }
            vector<int> reach(cells); // @39
            deque<int> walk; // @40
            reach[player] = 1; // @41
            walk.push_back(player); // @42
            while (!walk.empty()) { // @43
                int pos = walk.front(); walk.pop_front(); // @44
                for (int d = 0; d < 4; ++d) { // @45
                    int r = pos / n + delta[d]; // @46
                    int c = pos % n + delta[d + 1]; // @47
                    if (r >= 0 && r < m && c >= 0 && c < n && maze[r][c] != '#') { // @48
                        int to = r * n + c; // @49
                        if (to != box && reach[to] == 0) { // @50
                            reach[to] = 1; // @51
                            walk.push_back(to); // @52
                        }
                    }
                }
            }
            for (int d = 0; d < 4; ++d) { // @57
                int r = box / n - delta[d]; // @58
                int c = box % n - delta[d + 1]; // @59
                if (r >= 0 && r < m && c >= 0 && c < n && reach[r * n + c] == 1) { // @60
                    int u = box / n + delta[d]; // @61
                    int v = box % n + delta[d + 1]; // @62
                    if (u >= 0 && u < m && v >= 0 && v < n && maze[u][v] != '#') { // @63
                        int child = (u * n + v) * cells + box; // @64
                        if (dist[child] == 0) { // @65
                            dist[child] = dist[id] + 1; // @66
                            q.push_back(child); // @67
                        }
                    }
                }
            }
        }
        return -1; // @73
    }
};
%%
auto a=in.chars();
in.check(int(a.size()) >= 1 && int(a.size()) <= 4 && int(a[0].size()) <= 4,"地图尺寸无效。");
vector<int> counts(128);
for(auto& row:a) for(char c:row) {in.check(string("SBT.#").find(c)!=string::npos,"地图字符无效。"); counts[(unsigned char)c]++;}



in.check(counts[83] == 1,"特殊位置必须各有一个。");
in.check(counts[66] == 1,"特殊位置必须各有一个。");
in.check(counts[84] == 1,"特殊位置必须各有一个。");
return s.minPushBox(a);
