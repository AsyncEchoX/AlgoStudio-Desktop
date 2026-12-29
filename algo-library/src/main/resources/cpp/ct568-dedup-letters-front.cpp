class Solution {
public:
    string removeDuplicateLetters(const string& text) { // @5
        vector<int> last = vector<int>(26); // @6
        fill(last.begin(), last.end(), -1); // @7
        for (int i = 0; i < int(text.size()); ++i) { // @8
            last[text[i] - 'a'] = i; // @9
        }
        int start = 0; // @11
        string out = string(); // @12
        while (start < int(text.size())) { // @13
            int end = int(text.size()); // @14
            for (int pos : last) { // @15
                if (pos >= 0) { // @16
                    end = std::min(end, pos); // @17
                }
            }
            if (end == int(text.size())) { // @20
                break; // @21
            }
            int best = -1; // @23
            for (int i = start; i < end + 1; ++i) { // @24
                if (last[text[i] - 'a'] >= 0 && (best < 0 || text[i] < text[best])) { // @25
                    best = i; // @26
                }
            }
            out.push_back(text[best]); // @29
            last[text[best] - 'a'] = -1; // @30
            start = best + 1; // @31
        }
        return out; // @33
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 60, "text 长度应在 0 到 60 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.removeDuplicateLetters(text);
