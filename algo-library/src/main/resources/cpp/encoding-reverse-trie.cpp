class Solution {
public:
    int minimumLengthEncoding(vector<string>& words) { // @5
        vector<unordered_map<char, int>> children = vector<unordered_map<char, int>>(); // @6
        children.push_back(unordered_map<char, int>()); // @7
        vector<int> ends = vector<int>(); // @8
        for (const auto& word : words) { // @9
            int node = 0; // @10
            for (int i = int(word.size()) - 1; i > -1; --i) { // @11
                char ch = word[i]; // @12
                if (!children[node].contains(ch)) { // @13
                    children[node][ch] = int(children.size()); // @14
                    children.push_back(unordered_map<char, int>()); // @15
                }
                node = children[node][ch]; // @17
            }
            ends.push_back(node); // @19
        }
        unordered_set<int> used = unordered_set<int>(); // @21
        int total = 0; // @22
        for (int i = 0; i < int(words.size()); ++i) { // @23
            int pos = ends[i]; // @24
            if (int(children[pos].size()) == 0 && !used.contains(pos)) { // @25
                total += int(words[i].size()) + 1; // @26
                used.insert(pos); // @27
            }
        }
        return total; // @30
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
