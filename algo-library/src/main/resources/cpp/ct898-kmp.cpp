class Solution {
public:
    vector<string> stringMatching(const vector<string>& words) { // @5
        int n = int(words.size()); // @6
        vector<string> answer; // @7
        for (int i = 0; i < n; ++i) { // @8
            string pattern = words[i]; // @9
            int m = int(pattern.size()); // @10
            bool found = false; // @11
            vector<int> pi(m); // @12
            for (int p = 1; p < m; ++p) { // @13
                int q = pi[p - 1]; // @14
                while (q > 0 && pattern[p] != pattern[q]) { // @15
                    q = pi[q - 1]; // @16
                }
                if (pattern[p] == pattern[q]) { // @18
                    ++q; // @19
                }
                pi[p] = q; // @21
            }
            for (int j = 0; j < n; ++j) { // @23
                string text = words[j]; // @24
                if (int(text.size()) > m) { // @25
                    int q = 0; // @26
                    for (int p = 0; p < int(text.size()); ++p) { // @27
                        while (q > 0 && text[p] != pattern[q]) { // @28
                            q = pi[q - 1]; // @29
                        }
                        if (text[p] == pattern[q]) { // @31
                            ++q; // @32
                        }
                        if (q == m) { // @34
                            found = true; // @35
                            break; // @36
                        }
                    }
                }
                if (found) { // @40
                    break; // @41
                }
            }
            if (found) { // @44
                answer.push_back(pattern); // @45
            }
        }
        return answer; // @48
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,24);
for(const auto& w:a) { in.range(int(w.size()),1,30); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
in.check(set<string>(a.begin(),a.end()).size()==a.size(),"单词必须互不相同。");
return s.stringMatching(a);
