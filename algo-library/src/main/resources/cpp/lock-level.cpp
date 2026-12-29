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
        deque<string> queue = deque<string>(); // @17
        queue.push_back(start); // @18
        blocked.insert(start); // @19
        int moves = 0; // @20
        while (int(queue.size()) > 0) { // @21
            int size = int(queue.size()); // @22
            for (int k = 0; k < size; ++k) { // @23
                string state = queue.front(); // @24
                queue.pop_front(); // @25
                for (int i = 0; i < 4; ++i) { // @26
                    for (int way = 0; way < 2; ++way) { // @27
                        int delta = way == 0 ? 1 : 9; // @28
                        int value = ((state[i] - '0') + delta) % 10; // @29
                        string nxt = state.substr(0, i - 0) + to_string(value) + state.substr(i + 1, (int(state.size())) - (i + 1)); // @30
                        if (nxt == target) { // @31
                            return moves + 1; // @32
                        }
                        if (!blocked.contains(nxt)) { // @34
                            blocked.insert(nxt); // @35
                            queue.push_back(nxt); // @36
                        }
                    }
                }
            }
            moves += 1; // @41
        }
        return -1; // @43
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
