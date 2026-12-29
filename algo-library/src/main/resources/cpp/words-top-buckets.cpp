class Solution {
public:
    vector<string> topKFrequent(vector<string>& words, int k) { // @5
        unordered_map<string, int> freq = unordered_map<string, int>(); // @6
        vector<string> uniqueWords = vector<string>(); // @7
        for (const auto& word : words) { // @8
            if (!freq.contains(word)) { // @9
                uniqueWords.push_back(word); // @10
                freq[word] = 0; // @11
            }
            freq[word] += 1; // @13
        }
        vector<vector<string>> buckets = vector<vector<string>>(); // @15
        for (int i = 0; i < int(words.size()) + 1; ++i) { // @16
            buckets.push_back(vector<string>()); // @17
        }
        for (const auto& word : uniqueWords) { // @19
            buckets[freq[word]].push_back(word); // @20
        }
        vector<string> ans = vector<string>(); // @22
        for (int i = int(words.size()); i > 0; --i) { // @23
            sort(buckets[i].begin(), buckets[i].end()); // @24
            for (const auto& word : buckets[i]) { // @25
                if (int(ans.size()) == k) { // @26
                    return vector<string>(std::move(ans)); // @27
                }
                ans.push_back(word); // @29
            }
        }
        return ans; // @32
    }
};
%%
auto words = in.words();
auto k = in.num();
in.check(int(words.size()) <= 45, "最多输入 45 个单词。"s);
unordered_set<string> unique = unordered_set<string>();
for (const auto& wordIn : words) {
    in.check(1 <= int(wordIn.size()) && int(wordIn.size()) <= 16, "单词最长为 16 个字母。"s);
    for (char chIn : wordIn) {
        in.check('a' <= chIn && chIn <= 'z', "仅输入小写英文字母。"s);
    }
    unique.insert(wordIn);
}
in.check(0 <= k && k <= int(unique.size()), "k 应在 0 到不同单词数量之间。"s);
return s.topKFrequent(words, k);
