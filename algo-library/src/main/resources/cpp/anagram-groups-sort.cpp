class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& words) { // @5
        unordered_map<string, int> index = unordered_map<string, int>(); // @6
        vector<vector<string>> ans = vector<vector<string>>(); // @7
        for (const auto& word : words) { // @8
            string key = [&] { auto key = word; sort(key.begin(), key.end()); return key; }(); // @9
            if (!index.contains(key)) { // @10
                index[key] = int(ans.size()); // @11
                ans.push_back(vector<string>()); // @12
            }
            int group = index[key]; // @14
            ans[group].push_back(word); // @15
        }
        return ans; // @17
    }
};
%%
auto words = in.words();
for (int i = 0; i < int(words.size()); ++i) {
    if (words[i] == "\"\""s) {
        words[i] = ""s;
    }
    in.check(int(words[i].size()) <= 128, "单词过长。"s);
    for (char ch : words[i]) {
        in.check('a' <= ch && ch <= 'z', "请输入小写单词。"s);
    }
}
return s.groupAnagrams(words);
