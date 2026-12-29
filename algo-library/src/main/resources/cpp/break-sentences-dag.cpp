class Solution {
public:
    vector<string> wordBreak(const string& text, vector<string>& words) { // @5
        unordered_set<string> bank = unordered_set<string>(); // @6
        for (const auto& word : words) { // @7
            bank.insert(word); // @8
        }
        int n = int(text.size()); // @10
        vector<vector<int>> edges = vector<vector<int>>(); // @11
        for (int i = 0; i < n + 1; ++i) { // @12
            edges.push_back(vector<int>()); // @13
        }
        for (int i = n - 1; i > -1; --i) { // @15
            for (int j = i + 1; j < n + 1; ++j) { // @16
                if ((j == n || int(edges[j].size()) > 0) && bank.contains(text.substr(i, j - i))) { // @17
                    edges[i].push_back(j); // @18
                }
            }
        }
        vector<string> path = vector<string>(); // @22
        vector<string> result = vector<string>(); // @23
        collect(text, edges, 0, path, result); // @24
        return result; // @25
    }

    void collect(const string& text, vector<vector<int>>& edges, int pos, vector<string>& path, vector<string>& result) { // @28
        if (pos == int(text.size())) { // @29
            string sentence = [&] { string text; for (int k = 0; k < int(path.size()); ++k) { if (k) text += " "s; text += path[k]; } return text; }(); // @30
            result.push_back(sentence); // @31
            return; // @32
        }
        for (int end : edges[pos]) { // @34
            path.push_back(text.substr(pos, end - pos)); // @35
            collect(text, edges, end, path, result); // @36
            path.pop_back(); // @37
        }
        return; // @39
    }
};
%%
auto text = in.line();
auto words = in.words();
in.check(1 <= int(text.size()) && int(text.size()) <= 10, "text 长度应在 1 到 10 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= int(words.size()) && int(words.size()) <= 14, "请输入 1 至 14 个小写单词。"s);
for (const auto& wIn : words) {
    in.check(1 <= int(wIn.size()) && int(wIn.size()) <= 12, "每个词的长度应在 1 至 12 之间。"s);
    for (char ch : wIn) {
        in.check('a' <= ch && ch <= 'z', "只接受小写英文字母。"s);
    }
}
return s.wordBreak(text, words);
