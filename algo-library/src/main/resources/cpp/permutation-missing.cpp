class Solution {
public:
    bool checkInclusion(const string& pattern, const string& text) { // @5
        vector<int> need = vector<int>(26); // @6
        int missing = int(pattern.size()); // @7
        for (char ch : pattern) { // @8
            need[ch - 'a'] += 1; // @9
        }
        for (int i = 0; i < int(text.size()); ++i) { // @11
            int add = text[i] - 'a'; // @12
            if (need[add] > 0) { // @13
                missing -= 1; // @14
            }
            need[add] -= 1; // @16
            if (i >= int(pattern.size())) { // @17
                int drop = text[i - int(pattern.size())] - 'a'; // @18
                need[drop] += 1; // @19
                if (need[drop] > 0) { // @20
                    missing += 1; // @21
                }
            }
            if (missing == 0) { // @24
                return true; // @25
            }
        }
        return false; // @28
    }
};
%%
auto pattern = in.line();
auto text = in.line();
in.check(1 <= int(pattern.size()) && int(pattern.size()) <= 24, "pattern 长度应在 1 到 24 之间。"s);
for (char symbol : pattern) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 1 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.checkInclusion(pattern, text);
