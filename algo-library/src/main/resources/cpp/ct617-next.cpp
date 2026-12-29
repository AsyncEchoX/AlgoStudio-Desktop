class Solution {
public:
    string findLongestWord(const string& s, const vector<string>& words) { // @5
        string best; // @6
        int n = int(s.size()); // @7
        vector<vector<int>> next(n + 1, vector<int>(26)); // @8
        fill(next[n].begin(), next[n].end(), n); // @9
        for (int i = n - 1; i >= 0; i--) { // @10
            next[i] = next[i + 1]; // @11
            next[i][s[i] - 'a'] = i; // @12
        }
        for (const auto& word : words) { // @14
            int j = 0, pos = 0; // @15
            for (char c : word) { // @16
                int hit = next[pos][c - 'a']; // @17
                if (hit == n) { // @18
                    break; // @19
                }
                pos = hit + 1; // @21
                j++; // @22
            }
            if (j == int(word.size()) && (word.size() > best.size() || (word.size() == best.size() && word < best))) { // @24
                best = word; // @25
            }
        }
        return best; // @28
    }
};
%%
string a=in.line();
auto words=in.words();
auto valid=[](const string& w){return all_of(w.begin(),w.end(),[](char ch){return ch>='a' && ch<='z';});};
in.check(a.size()<=50 && valid(a) && words.size()<=20,"首行长度至多 50，词数至多 20。");
for(const auto& w:words) in.check(!w.empty() && w.size()<=24 && valid(w),"单词为 1 至 24 个小写字母。");
return s.findLongestWord(a,words);
