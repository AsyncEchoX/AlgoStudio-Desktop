class Solution {
public:
    int countCharacters(const vector<string>& words, string chars) { // @5
        int total = 0; // @6
        string a = chars; // @7
        sort(a.begin(), a.end()); // @8
        for (const auto& word : words) { // @9
            string b = word; // @10
            sort(b.begin(), b.end()); // @11
            int j = 0; // @12
            for (char c : a) { // @13
                if (j < int(b.size()) && c == b[j]) { // @14
                    j++; // @15
                }
            }
            if (j == int(b.size())) { // @18
                total += int(word.size()); // @19
            }
        }
        return total; // @22
    }
};
%%
string a=in.line();
auto words=in.words();
auto valid=[](const string& w){return all_of(w.begin(),w.end(),[](char ch){return ch>='a' && ch<='z';});};
in.check(a.size()<=50 && valid(a) && words.size()<=20,"首行长度至多 50，词数至多 20。");
for(const auto& w:words) in.check(!w.empty() && w.size()<=24 && valid(w),"单词为 1 至 24 个小写字母。");
return s.countCharacters(words,a);
