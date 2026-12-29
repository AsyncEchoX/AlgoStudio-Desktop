class Solution {
public:
    int robotSim(vector<int>& commands, vector<vector<int>>& obstacles) { // @5
        int n = int(commands.size()); // @6
        unordered_set<int> blocked; // @7
        for (const auto& p : obstacles) { // @8
            blocked.insert(p[0] * 1000 + p[1]); // @9
        }
        vector<int> dx = {0,1,0,-1}; // @11
        vector<int> dy = {1,0,-1,0}; // @12
        int dir = 0; // @13
        int x = 0; // @14
        int y = 0; // @15
        int best = 0; // @16
        for (int i = 0; i < n; ++i) { // @17
            if (commands[i] == -2) { // @18
                dir = (dir + 3) % 4; // @19
            }
            else { // @21
                if (commands[i] == -1) { // @22
                    dir = (dir + 1) % 4; // @23
                }
                else { // @25
                    int steps = commands[i]; // @26
                    for (int j = 0; j < steps; ++j) { // @27
                        int u = x + dx[dir]; // @28
                        int v = y + dy[dir]; // @29
                        if (blocked.contains(u * 1000 + v)) { // @30
                            break; // @31
                        }
                        x = u; // @33
                        y = v; // @34
                        best = max(best, x * x + y * y); // @35
                    }
                }
            }
        }
        return best; // @40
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
