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
        for (int round = 1; round < size; ++round) { // @19
            for (int u = 0; u < size; ++u) { // @20
                if (dist[u] < 10000 && u != goal) { // @21
                    for (int d = 0; d < 4; ++d) { // @22
                        int r = u / n; // @23
                        int c = u % n; // @24
                        int travel = 0; // @25
                        bool rolling = true; // @26
                        while (rolling) { // @27
                            int a = r + dr[d]; // @28
                            int b = c + dc[d]; // @29
                            if (a < 0 || a >= m || b < 0 || b >= n || maze[a][b] == 1) { // @30
                                break; // @31
                            }
                            r = a; // @33
                            c = b; // @34
                            travel += 1; // @35
                            rolling = r * n + c != goal; // @36
                        }
                        if (travel > 0) { // @38
                            int v = r * n + c; // @39
                            int cost = dist[u] + travel; // @40
                            string word = path[u] + moves[d]; // @41
                            if (cost < dist[v] || (cost == dist[v] && word < path[v])) { // @42
                                dist[v] = cost; // @43
                                path[v] = word; // @44
                            }
                        }
                    }
                }
            }
        }
        if (dist[goal] < 10000) { // @51
            return path[goal]; // @52
        }
        return "impossible"; // @54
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
