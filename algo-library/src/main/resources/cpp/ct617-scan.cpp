class Solution {
public:
    string findLongestWord(const string& s, const vector<string>& words) { // @5
        string best; // @6
        for (const auto& word : words) { // @7
            int j = 0; // @8
            for (char c : s) { // @9
                if (j < int(word.size()) && c == word[j]) { // @10
                    j++; // @11
                }
            }
            if (j == int(word.size()) && (word.size() > best.size() || (word.size() == best.size() && word < best))) { // @14
                best = word; // @15
            }
        }
        return best; // @18
    }
};
%%
string a=in.line();
auto words=in.words();
auto valid=[](const string& w){return all_of(w.begin(),w.end(),[](char ch){return ch>='a' && ch<='z';});};
in.check(a.size()<=50 && valid(a) && words.size()<=20,"首行长度至多 50，词数至多 20。");
for(const auto& w:words) in.check(!w.empty() && w.size()<=24 && valid(w),"单词为 1 至 24 个小写字母。");
return s.findLongestWord(a,words);
