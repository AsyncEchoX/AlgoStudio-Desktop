class Solution {
public:
    vector<int> snakeGame(int w, int h, vector<vector<int>>& food, const string& s) { // @5
        int n = int(s.size()); // @6
        vector<int> out(n); // @7
        int score = 0; // @8
        bool alive = true; // @9
        int count = int(food.size()); // @10
        if (count > 0 && food[0][0] == 0 && food[0][1] == 0) { // @11
            throw invalid_argument("食物不能与蛇身重合。"); // @12
        }
        deque<int> body; // @14
        body.push_back(0); // @15
        unordered_set<int> used{0}; // @16
        for (int i = 0; i < n; ++i) { // @17
            out[i] = -1; // @18
            if (alive) { // @19
                int pos = body.back(); // @20
                char d = s[i]; // @21
                int r = pos / w; // @22
                int c = pos % w; // @23
                if (d == 'U') { // @24
                    r -= 1; // @25
                }
                if (d == 'D') { // @27
                    r += 1; // @28
                }
                if (d == 'L') { // @30
                    c -= 1; // @31
                }
                if (d == 'R') { // @33
                    c += 1; // @34
                }
                bool eat = score < count && r == food[score][0] && c == food[score][1]; // @36
                if (eat == false) { // @37
                    int tail = body.front(); body.pop_front(); // @38
                    used.erase(tail); // @39
                }
                int next = r * w + c; // @41
                alive = r >= 0 && r < h && c >= 0 && c < w; // @42
                if (used.contains(next)) { // @43
                    alive = false; // @44
                }
                if (alive) { // @46
                    body.push_back(next); // @47
                    used.insert(next); // @48
                    if (eat) { // @49
                        score += 1; // @50
                        if (score < count) { // @51
                            int fresh = food[score][0] * w + food[score][1]; // @52
                            if (used.contains(fresh)) { // @53
                                throw invalid_argument("食物不能与蛇身重合。"); // @54
                            }
                        }
                    }
                    out[i] = score; // @58
                }
            }
        }
        return out; // @62
    }
};
%%
int w=in.range(in.num(),1,8),h=in.range(in.num(),1,8);auto f=in.grid();auto d=in.line();
in.check(f.size()<=12 && regex_match(d,regex("[UDLR]{1,24}")),"操作无效。");
for(auto p:f) in.check(p.size()==2 && p[0]>=0 && p[0]<h && p[1]>=0 && p[1]<w,"食物位置无效。");
return s.snakeGame(w,h,f,d);
