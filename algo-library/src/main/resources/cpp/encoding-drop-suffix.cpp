class Solution {
public:
    int minimumLengthEncoding(vector<string>& words) { // @5
        unordered_set<string> keep = unordered_set<string>(); // @6
        for (const auto& word : words) { // @7
            keep.insert(word); // @8
        }
        for (const auto& word : words) { // @10
            for (int i = 1; i < int(word.size()); ++i) { // @11
                string suffix = word.substr(i, (int(word.size())) - i); // @12
                keep.erase(suffix); // @13
            }
        }
        int total = 0; // @16
        for (const auto& word : words) { // @17
            if (keep.contains(word)) { // @18
                total += int(word.size()) + 1; // @19
                keep.erase(word); // @20
            }
        }
        return total; // @23
    }
};
%%
auto words = in.words();
in.check(int(words.size()) <= 14, "至多 14 个单词。"s);
int totalIn = 0;
for (const auto& wordIn : words) {
    totalIn += int(wordIn.size());
    in.check(totalIn <= 72 && (1 <= int(wordIn.size()) && int(wordIn.size()) <= 14), "单词须非空，最长 14 个字母，总长至多 72。"s);
    for (char chIn : wordIn) {
        in.check('a' <= chIn && chIn <= 'z', "只允许小写英文字母。"s);
    }
}
return s.minimumLengthEncoding(words);
