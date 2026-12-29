class Solution {
public:
    int robotSim(vector<int>& commands, vector<vector<int>>& obstacles) { // @5
        int n = int(commands.size()); // @6
        vector<int> dx = {0,1,0,-1}; // @7
        vector<int> dy = {1,0,-1,0}; // @8
        int dir = 0; // @9
        int x = 0; // @10
        int y = 0; // @11
        int best = 0; // @12
        for (int i = 0; i < n; ++i) { // @13
            if (commands[i] == -2) { // @14
                dir = (dir + 3) % 4; // @15
            }
            else { // @17
                if (commands[i] == -1) { // @18
                    dir = (dir + 1) % 4; // @19
                }
                else { // @21
                    int steps = commands[i]; // @22
                    for (const auto& p : obstacles) { // @23
                        int along = (p[0] - x) * dx[dir] + (p[1] - y) * dy[dir]; // @24
                        int side = (p[0] - x) * dy[dir] - (p[1] - y) * dx[dir]; // @25
                        if (side == 0 && along > 0) { // @26
                            steps = min(steps, along - 1); // @27
                        }
                    }
                    x += dx[dir] * steps; // @30
                    y += dy[dir] * steps; // @31
                    best = max(best, x * x + y * y); // @32
                }
            }
        }
        return best; // @36
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=16,"数据尺寸无效。");
for(int x:a) in.range(x,-2,9);
auto b=in.grid();
in.check(int(b.size())>=0 && int(b.size())<=12 && (int(b.size())==0 || int(b[0].size())==2),"数据尺寸无效。");
for(auto& row:b) for(int x:row) in.range(x,-100,100);

for(int v:a) in.check(v!=0,"指令不能是零。");
return s.robotSim(a,b);
