class Solution {
public:
    int ladderLength(const string& start, const string& end, vector<string>& words) { // @5
        unordered_set<string> bank = unordered_set<string>(); // @6
        for (const auto& word : words) { // @7
            bank.insert(word); // @8
        }
        if (!bank.contains(end)) { // @10
            return 0; // @11
        }
        vector<string> front = vector<string>(); // @13
        vector<string> back = vector<string>(); // @14
        front.push_back(start); // @15
        back.push_back(end); // @16
        unordered_map<string, int> owner = unordered_map<string, int>(); // @17
        owner[start] = 0; // @18
        owner[end] = 1; // @19
        int side = 0; // @20
        int moves = 1; // @21
        while (int(front.size()) > 0 && int(back.size()) > 0) { // @22
            if (int(front.size()) > int(back.size())) { // @23
                vector<string> tmp = front; // @24
                front = back; // @25
                back = tmp; // @26
                side = 1 - side; // @27
            }
            vector<string> upcoming = vector<string>(); // @29
            for (const auto& src : front) { // @30
                for (int i = 0; i < int(src.size()); ++i) { // @31
                    for (int letter = 0; letter < 26; ++letter) { // @32
                        char ch = char(letter + 97); // @33
                        if (src[i] == ch) { // @34
                            continue; // @35
                        }
                        string nxt = src.substr(0, i - 0) + string(1, ch) + src.substr(i + 1, (int(src.size())) - (i + 1)); // @37
                        if (owner.contains(nxt) && owner[nxt] != side) { // @38
                            return moves + 1; // @39
                        }
                        if (bank.contains(nxt) && !owner.contains(nxt)) { // @41
                            upcoming.push_back(nxt); // @42
                            owner[nxt] = side; // @43
                        }
                    }
                }
            }
            front = upcoming; // @48
            moves += 1; // @49
        }
        return 0; // @51
    }
};
%%
auto start = in.line();
auto end = in.line();
auto words = in.words();
in.check(1 <= int(start.size()) && int(start.size()) <= 6, "start 长度应在 1 到 6 之间。"s);
for (char symbol : start) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= int(end.size()) && int(end.size()) <= 6, "end 长度应在 1 到 6 之间。"s);
for (char symbol : end) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(int(start.size()) == int(end.size()) && start != end, "起点终点应等长且不同。"s);
in.check(int(words.size()) <= 18, "最多 18 个候选词。"s);
for (const auto& wIn : words) {
    in.check(int(wIn.size()) == int(start.size()), "词长必须与起点一致。"s);
    for (char cIn : wIn) {
        in.check('a' <= cIn && cIn <= 'z', "仅支持小写字母。"s);
    }
}
return s.ladderLength(start, end, words);
