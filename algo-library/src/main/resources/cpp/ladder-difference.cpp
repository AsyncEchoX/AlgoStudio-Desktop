class Solution {
public:
    int ladderLength(const string& start, const string& end, vector<string>& words) { // @5
        unordered_set<string> seen = unordered_set<string>(); // @6
        deque<string> queue = deque<string>(); // @7
        queue.push_back(start); // @8
        seen.insert(start); // @9
        int moves = 1; // @10
        while (int(queue.size()) > 0) { // @11
            int width = int(queue.size()); // @12
            for (int i = 0; i < width; ++i) { // @13
                string cur = queue.front(); // @14
                queue.pop_front(); // @15
                for (const auto& word : words) { // @16
                    if (seen.contains(word)) { // @17
                        continue; // @18
                    }
                    int diff = 0; // @20
                    for (int j = 0; j < int(cur.size()); ++j) { // @21
                        if (cur[j] != word[j]) { // @22
                            diff += 1; // @23
                        }
                    }
                    if (diff == 1) { // @26
                        if (word == end) { // @27
                            return moves + 1; // @28
                        }
                        queue.push_back(word); // @30
                        seen.insert(word); // @31
                    }
                }
            }
            moves += 1; // @35
        }
        return 0; // @37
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
