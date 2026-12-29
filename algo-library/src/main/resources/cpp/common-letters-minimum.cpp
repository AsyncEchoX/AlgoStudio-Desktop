class Solution {
public:
    vector<string> commonChars(vector<string>& words) { // @5
        vector<int> common = vector<int>(26); // @6
        for (char ch : words[0]) { // @7
            common[static_cast<int>(ch) - static_cast<int>('a')] += 1; // @8
        }
        for (int i = 1; i < int(words.size()); ++i) { // @10
            vector<int> freq = vector<int>(26); // @11
            for (char ch : words[i]) { // @12
                freq[static_cast<int>(ch) - static_cast<int>('a')] += 1; // @13
            }
            for (int j = 0; j < 26; ++j) { // @15
                common[j] = std::min(common[j], freq[j]); // @16
            }
        }
        vector<string> result = vector<string>(); // @19
        for (int code = 0; code < 26; ++code) { // @20
            for (int j = 0; j < common[code]; ++j) { // @21
                result.push_back(string(1, char(static_cast<int>('a') + code))); // @22
            }
        }
        return result; // @25
    }
};
%%
auto words = in.words();
in.check(1 <= int(words.size()) && int(words.size()) <= 10, "请输入 1 至 10 个单词。"s);
for (const auto& wordIn : words) {
    in.check(1 <= int(wordIn.size()) && int(wordIn.size()) <= 20, "单词的长度在 1 至 20 之间。"s);
    for (char chIn : wordIn) {
        in.check('a' <= chIn && chIn <= 'z', "单词只含小写英文字母。"s);
    }
}
return s.commonChars(words);
