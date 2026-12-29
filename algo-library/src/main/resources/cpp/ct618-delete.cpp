class Solution {
public:
    int longestStrChain(const vector<string>& words) { // @5
        int n = int(words.size()); // @6
        vector<string> order = words; // @7
        stable_sort(order.begin(), order.end(), [](const string& a, const string& b) { return a.size() < b.size(); }); // @8
        int best = 1; // @9
        unordered_map<string, int> chain; // @10
        for (int i = 0; i < n; ++i) { // @11
            const string& w = order[i]; // @12
            int cur = 1; // @13
            for (int j = 0; j < int(w.size()); ++j) { // @14
                string prev = w.substr(0, j) + w.substr(j + 1); // @15
                int old = chain.count(prev) ? chain.at(prev) : 0; // @16
                cur = max(cur, old + 1); // @17
            }
            chain[w] = cur; // @19
            best = max(best, cur); // @20
        }
        return best; // @22
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,18);
for(const auto& w:a) { in.range(int(w.size()),1,12); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
return s.longestStrChain(a);
