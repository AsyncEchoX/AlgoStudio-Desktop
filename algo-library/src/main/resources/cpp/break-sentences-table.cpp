class Solution {
public:
    vector<string> wordBreak(const string& text, vector<string>& words) { // @5
        unordered_set<string> bank = unordered_set<string>(); // @6
        for (const auto& word : words) { // @7
            bank.insert(word); // @8
        }
        int n = int(text.size()); // @10
        vector<vector<string>> dp = vector<vector<string>>(); // @11
        for (int i = 0; i < n + 1; ++i) { // @12
            dp.push_back(vector<string>()); // @13
        }
        dp[n].push_back(""s); // @15
        for (int i = n - 1; i > -1; --i) { // @16
            for (int j = i + 1; j < n + 1; ++j) { // @17
                string token = text.substr(i, j - i); // @18
                if (bank.contains(token)) { // @19
                    for (const auto& tail : dp[j]) { // @20
                        string line = int(tail.size()) == 0 ? token : token + " "s + tail; // @21
                        dp[i].push_back(line); // @22
                    }
                }
            }
        }
        return dp[0]; // @27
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
