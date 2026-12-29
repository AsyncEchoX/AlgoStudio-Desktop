class Solution {
public:
    vector<string> findRepeatedDnaSequences(const string& text) { // @5
        string alphabet = "ACGT"s; // @6
        int mask = (1 << 20) - 1; // @7
        int code = 0; // @8
        unordered_map<int, int> count = unordered_map<int, int>(); // @9
        vector<string> result = vector<string>(); // @10
        for (int i = 0; i < int(text.size()); ++i) { // @11
            int value = int(alphabet.find(text[i])); // @12
            code = (code << 2 | value) & mask; // @13
            if (i >= 9) { // @14
                count[code] = (count.contains(code) ? count.at(code) : 0) + 1; // @15
                if (count[code] == 2) { // @16
                    result.push_back(text.substr(i - 9, (i + 1) - (i - 9))); // @17
                }
            }
        }
        return result; // @21
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("ACGT"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.findRepeatedDnaSequences(text);
