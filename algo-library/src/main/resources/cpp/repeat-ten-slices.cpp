class Solution {
public:
    vector<string> findRepeatedDnaSequences(const string& text) { // @5
        unordered_set<string> seen = unordered_set<string>(); // @6
        unordered_set<string> emitted = unordered_set<string>(); // @7
        vector<string> result = vector<string>(); // @8
        for (int i = 0; i < int(text.size()) - 9; ++i) { // @9
            string token = text.substr(i, (i + 10) - i); // @10
            if (seen.contains(token) && !emitted.contains(token)) { // @11
                result.push_back(token); // @12
                emitted.insert(token); // @13
            }
            seen.insert(token); // @15
        }
        return result; // @17
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("ACGT"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.findRepeatedDnaSequences(text);
