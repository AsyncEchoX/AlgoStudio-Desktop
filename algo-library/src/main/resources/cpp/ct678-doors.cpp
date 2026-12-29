class Solution {
public:
    int minimalSteps(vector<vector<char>>& maze) { // @5
        int m = int(maze.size()); // @6
        int n = int(maze[0].size()); // @7
        int cells = m * n; // @8
        vector<int> delta = {-1, 0, 1, 0, -1}; // @9
        vector<int> points(3); // @10
        int k = 0; // @11
        int target = -1; // @12
        for (int r = 0; r < m; ++r) { // @13
            for (int c = 0; c < n; ++c) { // @14
                int id = r * n + c; // @15
                if (maze[r][c] == 'S') { // @16
                    points[0] = id; // @17
                }
                if (maze[r][c] == 'T') { // @19
                    target = id; // @20
                }
                if (maze[r][c] == 'M') { // @22
                    k += 1; // @23
                    points[k] = id; // @24
                }
            }
        }
        int states = 1 << k; // @28
        deque<int> q; // @29
        vector<vector<int>> dist(k + 1, vector<int>(cells)); // @30
        for (int i = 0; i < k + 1; ++i) { // @31
            fill(dist[i].begin(),dist[i].end(),10000); // @32
            dist[i][points[i]] = 0; // @33
            q.push_back(points[i]); // @34
            while (!q.empty()) { // @35
                int pos = q.front(); q.pop_front(); // @36
                for (int d = 0; d < 4; ++d) { // @37
                    int r = pos / n + delta[d]; // @38
                    int c = pos % n + delta[d + 1]; // @39
                    if (r >= 0 && r < m && c >= 0 && c < n && maze[r][c] != '#') { // @40
                        int to = r * n + c; // @41
                        if (dist[i][to] == 10000) { // @42
                            dist[i][to] = dist[i][pos] + 1; // @43
                            q.push_back(to); // @44
                        }
                    }
                }
            }
        }
        vector<vector<int>> dp(states, vector<int>(k + 1)); // @50
        for (int i = 0; i < states; ++i) { // @51
            fill(dp[i].begin(),dp[i].end(),10000); // @52
        }
        dp[0][0] = 0; // @54
        int best = 10000; // @55
        for (int mask = 0; mask < states; ++mask) { // @56
            for (int i = 0; i < k + 1; ++i) { // @57
                if (dp[mask][i] < 10000) { // @58
                    if (mask == states - 1) { // @59
                        best = min(best, dp[mask][i] + dist[i][target]); // @60
                    }
                    for (int j = 1; j < k + 1; ++j) { // @62
                        int next = mask | (1 << (j - 1)); // @63
                        if (next != mask) { // @64
                            for (int z = 0; z < cells; ++z) { // @65
                                if (maze[z / n][z % n] == 'O') { // @66
                                    int total = dp[mask][i] + dist[i][z] + dist[j][z]; // @67
                                    dp[next][j] = min(dp[next][j], total); // @68
                                }
                            }
                        }
                    }
                }
            }
        }
        if (best < 10000) { // @76
            return best; // @77
        }
        return -1; // @79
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
