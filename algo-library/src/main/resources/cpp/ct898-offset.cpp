class Solution {
public:
    vector<string> stringMatching(const vector<string>& words) { // @5
        int n = int(words.size()); // @6
        vector<string> answer; // @7
        for (int i = 0; i < n; ++i) { // @8
            string pattern = words[i]; // @9
            int m = int(pattern.size()); // @10
            bool found = false; // @11
            for (int j = 0; j < n; ++j) { // @12
                if (i != j) { // @13
                    string text = words[j]; // @14
                    int limit = int(text.size()) - m; // @15
                    for (int start = 0; start <= limit; ++start) { // @16
                        int p = 0; // @17
                        while (p < m && pattern[p] == text[start + p]) { // @18
                            ++p; // @19
                        }
                        if (p == m) { // @21
                            found = true; // @22
                            break; // @23
                        }
                    }
                }
                if (found) { // @27
                    break; // @28
                }
            }
            if (found) { // @31
                answer.push_back(pattern); // @32
            }
        }
        return answer; // @35
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,24);
for(const auto& w:a) { in.range(int(w.size()),1,30); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
in.check(set<string>(a.begin(),a.end()).size()==a.size(),"单词必须互不相同。");
return s.stringMatching(a);
