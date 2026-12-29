class Solution {
public:
    int openLock(vector<string>& deadends, const string& target) { // @5
        unordered_set<string> blocked = unordered_set<string>(); // @6
        for (const auto& code : deadends) { // @7
            blocked.insert(code); // @8
        }
        string start = "0000"s; // @10
        if (blocked.contains(start) || blocked.contains(target)) { // @11
            return -1; // @12
        }
        if (target == start) { // @14
            return 0; // @15
        }
        vector<string> front = vector<string>(); // @17
        vector<string> back = vector<string>(); // @18
        front.push_back(start); // @19
        back.push_back(target); // @20
        unordered_map<string, int> origin = unordered_map<string, int>(); // @21
        origin[start] = 0; // @22
        origin[target] = 1; // @23
        int side = 0; // @24
        blocked.insert(start); // @25
        blocked.insert(target); // @26
        int moves = 0; // @27
        while (int(front.size()) > 0 && int(back.size()) > 0) { // @28
            if (int(front.size()) > int(back.size())) { // @29
                vector<string> tmp = front; // @30
                front = back; // @31
                back = tmp; // @32
                side = 1 - side; // @33
            }
            vector<string> upcoming = vector<string>(); // @35
            for (const auto& state : front) { // @36
                for (int i = 0; i < 4; ++i) { // @37
                    for (int way = 0; way < 2; ++way) { // @38
                        int delta = way == 0 ? 1 : 9; // @39
                        int digitValue = ((state[i] - '0') + delta) % 10; // @40
                        string nxt = state.substr(0, i - 0) + to_string(digitValue) + state.substr(i + 1, (int(state.size())) - (i + 1)); // @41
                        if (origin.contains(nxt) && origin[nxt] != side) { // @42
                            return moves + 1; // @43
                        }
                        if (!blocked.contains(nxt)) { // @45
                            blocked.insert(nxt); // @46
                            origin[nxt] = side; // @47
                            upcoming.push_back(nxt); // @48
                        }
                    }
                }
            }
            front = upcoming; // @53
            moves += 1; // @54
        }
        return -1; // @56
    }
};
%%
auto deadends = in.words();
auto target = in.line();
in.check(int(deadends.size()) <= 48, "禁用列表最多 48 个。"s);
in.check(4 <= int(target.size()) && int(target.size()) <= 4, "target 长度应在 4 到 4 之间。"s);
for (char symbol : target) {
    in.check("0123456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
for (const auto& code : deadends) {
    in.check(int(code.size()) == 4, "禁用密码必须恰好四位。"s);
    for (char cIn : code) {
        in.check((cIn >= '0' && cIn <= '9'), "禁用密码必须全部是数字。"s);
    }
}
return s.openLock(deadends, target);
