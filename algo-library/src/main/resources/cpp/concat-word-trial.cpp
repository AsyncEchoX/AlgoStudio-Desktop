class Solution {
public:
    vector<int> findSubstring(const string& text, vector<string>& words) { // @5
        int width = int(words[0].size()); // @6
        unordered_map<string, int> need = unordered_map<string, int>(); // @7
        for (const auto& word : words) { // @8
            need[word] = (need.contains(word) ? need.at(word) : 0) + 1; // @9
        }
        vector<int> answer = vector<int>(); // @11
        for (int i = 0; i < int(text.size()) - int(words.size()) * width + 1; ++i) { // @12
            unordered_map<string, int> count = unordered_map<string, int>(); // @13
            bool valid = true; // @14
            for (int j = 0; j < int(words.size()); ++j) { // @15
                int pos = i + j * width; // @16
                string item = text.substr(pos, (pos + width) - pos); // @17
                count[item] = (count.contains(item) ? count.at(item) : 0) + 1; // @18
                if (count[item] > (need.contains(item) ? need.at(item) : 0)) { // @19
                    valid = false; // @20
                    break; // @21
                }
            }
            if (valid) { // @24
                answer.push_back(i); // @25
            }
        }
        return answer; // @28
    }
};
%%
auto text = in.line();
auto words = in.words();
in.check(0 <= int(text.size()) && int(text.size()) <= 58, "text 长度应在 0 到 58 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= int(words.size()) && int(words.size()) <= 8, "请输入 1 至 8 个单词。"s);
for (const auto& token : words) {
    in.check((1 <= int(token.size()) && int(token.size()) <= 8) && int(token.size()) == int(words[0].size()), "单词非空且长度相等，最多 8 个字母。"s);
    for (char sym : token) {
        in.check('a' <= sym && sym <= 'z', "请使用小写字母。"s);
    }
}
return s.findSubstring(text, words);
