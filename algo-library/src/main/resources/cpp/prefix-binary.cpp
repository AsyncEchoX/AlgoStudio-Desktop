class Solution {
public:
    string longestCommonPrefix(vector<string>& words) { // @5
        if (int(words.size()) == 0) { // @6
            return ""; // @7
        }
        int lo = 0, hi = int(words[0].size()); // @9
        for (const string& word : words) { // @10
            hi = min(hi, int(word.size())); // @11
        }
        while (lo < hi) { // @13
            int k = lo + (hi - lo + 1) / 2; // @14
            bool ok = true; // @15
            for (int i = 1; i < int(words.size()) && ok; i++) { // @16
                const string& word = words[i]; // @17
                for (int j = 0; j < k; j++) { // @18
                    if (word[j] != words[0][j]) { // @19
                        ok = false; // @20
                        break; // @21
                    }
                }
            }
            if (ok) { // @25
                lo = k; // @26
            } else { // @27
                hi = k - 1; // @28
            }
        }
        return words[0].substr(0, lo); // @31
    }
};
%%
auto a=in.words();
in.check(a.size()<=32,"最多 32 个单词");
for(auto& x:a) {
    if(x=="\"\"") x="";
    in.check(x.size()<=80 && x.find_first_not_of("abcdefghijklmnopqrstuvwxyz")==string::npos,"每项限 80 个小写字母");
}
return s.longestCommonPrefix(a);
