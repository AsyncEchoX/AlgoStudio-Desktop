class Solution {
public:
    int countCharacters(const vector<string>& words, string chars) { // @5
        int total = 0; // @6
        vector<int> stock(26); // @7
        for (char c : chars) { // @8
            stock[c-'a']++; // @9
        }
        for (const auto& word : words) { // @11
            auto left = stock; // @12
            bool ok = true; // @13
            for (char c : word) { // @14
                int i = c-'a'; // @15
                left[i]--; // @16
                if (left[i] < 0) { // @17
                    ok = false; // @18
                    break; // @19
                }
            }
            if (ok) { // @22
                total += int(word.size()); // @23
            }
        }
        return total; // @26
    }
};
%%
string a=in.line();
auto words=in.words();
auto valid=[](const string& w){return all_of(w.begin(),w.end(),[](char ch){return ch>='a' && ch<='z';});};
in.check(a.size()<=50 && valid(a) && words.size()<=20,"首行长度至多 50，词数至多 20。");
for(const auto& w:words) in.check(!w.empty() && w.size()<=24 && valid(w),"单词为 1 至 24 个小写字母。");
return s.countCharacters(words,a);
