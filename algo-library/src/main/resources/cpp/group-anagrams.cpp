class Solution {
public:
    vector<vector<string>> groupAnagrams(const vector<string>& words) { // @5
        unordered_map<string, size_t> groups; // @6 映射频数键到已有分组的下标
        vector<vector<string>> ans; // 保持每组第一次出现的次序
        for (const string& word : words) { // @7
            array<int, 26> freq{}; // @8
            for (char c : word) { // @9
                ++freq[c - 'a']; // @10
            }
            string key; // 为当前单词构造频率签名
            for (int x : freq) key += to_string(x) + ','; // @12 用逗号分隔，避免两个频数组合后混淆
            auto [it, created] = groups.try_emplace(key, ans.size()); // 返回迭代器和插入标记。新键保存下一组的下标，已有键保留原下标
            if (created) ans.emplace_back(); // 只在初次见到这个频数键时新建分组
            ans[it->second].push_back(word); // @13 用稳定的组下标取出目标组，按值复制这个单词
        }
        return ans; // @15 输出按首次出现顺序保存的所有分组
    }
};
%%
auto raw = in.line();
vector<string> words;
if (raw != "[]") {
    istringstream tokens(raw);
    for (string word; tokens >> word;) {
        if (word == "\"\"") word.clear();
        in.check(word.size() <= 32 && word.find_first_not_of("abcdefghijklmnopqrstuvwxyz") == string::npos,
                 "每个单词限 32 个小写英文字母");
        words.push_back(word);
    }
    if (words.empty()) words.emplace_back();
}
in.check(words.size() <= 45, "单词数最多 45 个");
return s.groupAnagrams(words);
