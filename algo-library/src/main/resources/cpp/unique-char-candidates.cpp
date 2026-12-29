class Solution {
public:
    int firstUniqChar(const string& text) { // @5
        vector<int> counts = vector<int>(26); // @6
        deque<int> pending = deque<int>(); // @7
        for (int i = 0; i < int(text.size()); ++i) { // @8
            int code = static_cast<int>(text[i]) - static_cast<int>('a'); // @9
            counts[code] += 1; // @10
            if (counts[code] == 1) { // @11
                pending.push_back(i); // @12
            }
            while (int(pending.size()) > 0 && counts[static_cast<int>(text[pending.front()]) - static_cast<int>('a')] > 1) { // @14
                pending.pop_front(); // @15
            }
        }
        if (int(pending.size()) == 0) { // @18
            return -1; // @19
        }
        return pending.front(); // @21
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.firstUniqChar(text);
