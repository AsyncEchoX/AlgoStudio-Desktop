class Solution {
public:
    bool isRobotBounded(const string& s) { // @5
        int n = int(s.size()); // @6
        int x = 0; // @7
        int y = 0; // @8
        vector<int> dx = {0,1,0,-1}; // @9
        vector<int> dy = {1,0,-1,0}; // @10
        int dir = 0; // @11
        for (int i = 0; i < n; ++i) { // @12
            char op = s[i]; // @13
            if (op == 'G') { // @14
                x += dx[dir]; // @15
                y += dy[dir]; // @16
            }
            else { // @18
                dir = (dir + (op == 'R' ? 1 : 3)) % 4; // @19
            }
        }
        return (x == 0 && y == 0) || dir != 0; // @22
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[GLR]{1,40}")),"指令无效。");
return s.isRobotBounded(t);
