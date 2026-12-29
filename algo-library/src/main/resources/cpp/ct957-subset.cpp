class Solution {
public:
    vector<int> findNumOfValidWords(vector<string>& words, vector<string>& puzzles) { // @5
        int n = int(words.size()); // @6
        unordered_map<int,int> freq; // @7
        for (int i = 0; i < n; ++i) { // @8
            int mask = 0; // @9
            int width = int(words[i].size()); // @10
            for (int j = 0; j < width; ++j) { // @11
                int bit = words[i][j] - 'a'; // @12
                mask |= 1 << bit; // @13
            }
            freq[mask] += 1; // @15
        }
        vector<int> out; // @17
        for (const auto& p : puzzles) { // @18
            int first = 1 << (p[0] - 'a'); // @19
            int rest = 0; // @20
            for (int j = 1; j < 7; ++j) { // @21
                rest |= 1 << (p[j] - 'a'); // @22
            }
            int count = freq.count(first) ? freq.at(first) : 0; // @24
            int sub = rest; // @25
            while (sub > 0) { // @26
                int key = first | sub; // @27
                count += freq.count(key) ? freq.at(key) : 0; // @28
                sub = (sub - 1) & rest; // @29
            }
            out.push_back(count); // @31
        }
        return out; // @33
    }
};
%%
auto w=in.words(),p=in.words();
in.check(int(w.size()) >= 1 && int(w.size()) <= 32 && int(p.size()) >= 1 && int(p.size()) <= 12,"单词或谜面数量不在范围内。");
for(auto& t:w)in.check(regex_match(t,regex("[a-z]{4,50}")),"单词无效。");
for(auto& t:p)in.check(regex_match(t,regex("[a-z]{7}"))&&set<char>(t.begin(),t.end()).size()==7,"谜面应由七个互异字母构成。");
return s.findNumOfValidWords(w,p);
