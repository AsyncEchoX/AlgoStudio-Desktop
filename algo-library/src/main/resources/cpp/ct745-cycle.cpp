class Solution {
public:
    bool isRobotBounded(const string& s) { // @5
        int n = int(s.size()); // @6
        int x = 0; // @7
        int y = 0; // @8
        int dx = 0; // @9
        int dy = 1; // @10
        for (int turn = 0; turn < 4; ++turn) { // @11
            for (int i = 0; i < n; ++i) { // @12
                char op = s[i]; // @13
                if (op == 'G') { // @14
                    x += dx; // @15
                    y += dy; // @16
                }
                else { // @18
                    int old = dx; // @19
                    dx = op == 'R' ? dy : -dy; // @20
                    dy = op == 'R' ? -old : old; // @21
                }
            }
        }
        return x == 0 && y == 0; // @25
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[GLR]{1,40}")),"指令无效。");
return s.isRobotBounded(t);
