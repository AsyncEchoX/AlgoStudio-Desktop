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
            int pos = player; // @39
            for (int d = 0; d < 4; ++d) { // @40
                int r = pos / n + delta[d]; // @41
                int c = pos % n + delta[d + 1]; // @42
                if (r >= 0 && r < m && c >= 0 && c < n && maze[r][c] != '#') { // @43
                    int to = r * n + c; // @44
                    if (to != box) { // @45
                        int child = box * cells + to; // @46
                        if (dist[child] == 0 || dist[child] > dist[id]) { // @47
                            dist[child] = dist[id]; // @48
                            q.push_front(child); // @49
                        }
                    }
                    else { // @52
                        int u = r + delta[d]; // @53
                        int v = c + delta[d + 1]; // @54
                        if (u >= 0 && u < m && v >= 0 && v < n && maze[u][v] != '#') { // @55
                            int child = (u * n + v) * cells + box; // @56
                            if (dist[child] == 0 || dist[child] > dist[id] + 1) { // @57
                                dist[child] = dist[id] + 1; // @58
                                q.push_back(child); // @59
                            }
                        }
                    }
                }
            }
        }
        return -1; // @66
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
