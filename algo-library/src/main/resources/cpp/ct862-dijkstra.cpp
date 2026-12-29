class Solution {
public:
    string findShortestWay(vector<vector<int>>& maze, vector<int>& ball, vector<int>& hole) { // @5
        int m = int(maze.size()); // @6
        int n = int(maze[0].size()); // @7
        int size = m * n; // @8
        int start = ball[0] * n + ball[1]; // @9
        int goal = hole[0] * n + hole[1]; // @10
        vector<int> dr = {1,0,0,-1}; // @11
        vector<int> dc = {0,-1,1,0}; // @12
        string moves = "dlru"; // @13
        vector<int> dist(size); // @14
        fill(dist.begin(), dist.end(), 10000); // @15
        vector<string> path(size); // @16
        dist[start] = 0; // @17
        path[start] = ""; // @18
        vector<int> done(size); // @19
        for (int turn = 0; turn < size; ++turn) { // @20
            int u = -1; // @21
            for (int i = 0; i < size; ++i) { // @22
                if (done[i] == 0 && dist[i] < 10000) { // @23
                    if (u < 0 || dist[i] < dist[u] || (dist[i] == dist[u] && path[i] < path[u])) { // @24
                        u = i; // @25
                    }
                }
            }
            if (u < 0) { // @29
                break; // @30
            }
            done[u] = 1; // @32
            if (u == goal) { // @33
                return path[u]; // @34
            }
            for (int d = 0; d < 4; ++d) { // @36
                int r = u / n; // @37
                int c = u % n; // @38
                int travel = 0; // @39
                bool rolling = true; // @40
                while (rolling) { // @41
                    int a = r + dr[d]; // @42
                    int b = c + dc[d]; // @43
                    if (a < 0 || a >= m || b < 0 || b >= n || maze[a][b] == 1) { // @44
                        break; // @45
                    }
                    r = a; // @47
                    c = b; // @48
                    travel += 1; // @49
                    rolling = r * n + c != goal; // @50
                }
                if (travel > 0) { // @52
                    int v = r * n + c; // @53
                    int cost = dist[u] + travel; // @54
                    string word = path[u] + moves[d]; // @55
                    if (cost < dist[v] || (cost == dist[v] && word < path[v])) { // @56
                        dist[v] = cost; // @57
                        path[v] = word; // @58
                    }
                }
            }
        }
        return "impossible"; // @63
    }
};
%%
auto maze=in.grid();
in.check(int(maze.size())>=1 && int(maze.size())<=5,"数据尺寸无效。");
for(auto& row:maze) for(int x:row) in.range(x,0,1);

auto ball=in.ints();
in.check(int(ball.size())>=2 && int(ball.size())<=2,"数据尺寸无效。");
for(int x:ball) in.range(x,0,4);
auto hole=in.ints();
in.check(int(hole.size())>=2 && int(hole.size())<=2,"数据尺寸无效。");
for(int x:hole) in.range(x,0,4);
in.check(int(maze[0].size()) <= 5 && ball[0] < int(maze.size()) && ball[1] < int(maze[0].size()) && hole[0] < int(maze.size()) && hole[1] < int(maze[0].size()),"坐标或列数无效。");
in.check(maze[ball[0]][ball[1]] == 0 && maze[hole[0]][hole[1]] == 0 && (ball[0] != hole[0] || ball[1] != hole[1]),"起点和洞口必须是不同空地。");
return s.findShortestWay(maze,ball,hole);
