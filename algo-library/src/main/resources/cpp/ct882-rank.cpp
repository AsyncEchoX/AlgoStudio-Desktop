class Solution {
public:
    bool isAlienSorted(vector<string>& words, string order) { // @5
        int n = int(words.size()); // @6
        vector<int> rank(26); // @7
        for (int i = 0; i < 26; ++i) { // @8
            int x = order[i] - 'a'; // @9
            rank[x] = i; // @10
        }
        for (int i = 1; i < n; ++i) { // @12
            const string& a = words[i - 1]; // @13
            const string& b = words[i]; // @14
            int m = int(min(a.size(), b.size())); // @15
            int j = 0; // @16
            while (j < m && a[j] == b[j]) { // @17
                j += 1; // @18
            }
            if (j == m) { // @20
                if (a.size() > b.size()) { // @21
                    return false; // @22
                }
            }
            else { // @25
                int u = a[j] - 'a'; // @26
                int v = b[j] - 'a'; // @27
                if (rank[u] > rank[v]) { // @28
                    return false; // @29
                }
            }
        }
        return true; // @33
    }
};
%%
auto w=in.words();auto t=in.line();
in.check(int(w.size()) >= 1 && int(w.size()) <= 16,"单词数无效。");
for(auto& x:w)in.check(regex_match(x,regex("[a-z]{1,16}")),"单词无效。");
in.check(regex_match(t,regex("[a-z]{26}")) && set<char>(t.begin(),t.end()).size()==26,"字母表无效。");
return s.isAlienSorted(w,t);
