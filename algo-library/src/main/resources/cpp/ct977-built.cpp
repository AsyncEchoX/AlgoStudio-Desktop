class Solution {
public:
    string longestWord(const vector<string>& words) { // @5
        int n = int(words.size()); // @6
        string best = ""; // @7
        vector<string> ordered = words; // @8
        sort(ordered.begin(), ordered.end()); // @9
        unordered_set<string> built; // @10
        built.insert(""); // @11
        for (int i = 0; i < n; ++i) { // @12
            string word = ordered[i]; // @13
            string prefix = word.substr(0, word.size() - 1); // @14
            if (built.count(prefix)) { // @15
                built.insert(word); // @16
                if (int(word.size()) > int(best.size())) { // @17
                    best = word; // @18
                }
            }
        }
        return best; // @22
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,32);
for(const auto& w:a) { in.range(int(w.size()),1,16); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
return s.longestWord(a);
