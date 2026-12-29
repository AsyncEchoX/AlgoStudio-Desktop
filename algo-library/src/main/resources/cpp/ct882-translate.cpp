class Solution {
public:
    bool isAlienSorted(vector<string>& words, string order) { // @5
        int n = int(words.size()); // @6
        vector<string> codes(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            string word; // @9
            int m = int(words[i].size()); // @10
            for (int j = 0; j < m; ++j) { // @11
                int pos = int(order.find(words[i][j])); // @12
                word.push_back(char('a' + pos)); // @13
            }
            codes[i] = word; // @15
        }
        auto sorted = codes; // @17
        sort(sorted.begin(), sorted.end()); // @18
        return codes == sorted; // @19
    }
};
%%
auto w=in.words();auto t=in.line();
in.check(int(w.size()) >= 1 && int(w.size()) <= 16,"单词数无效。");
for(auto& x:w)in.check(regex_match(x,regex("[a-z]{1,16}")),"单词无效。");
in.check(regex_match(t,regex("[a-z]{26}")) && set<char>(t.begin(),t.end()).size()==26,"字母表无效。");
return s.isAlienSorted(w,t);
