class Solution {
public:
    int maxRepOpt1(const string& text) { // @5
        int n = int(text.size()); // @6
        vector<int> count(26); // @7
        for (int i = 0; i < n; ++i) { // @8
            int c = text[i] - 'a'; // @9
            ++count[c]; // @10
        }
        int best = 0; // @12
        for (int c = 0; c < 26; ++c) { // @13
            if (count[c] == 0) { // @14
                continue; // @15
            }
            int left = 0, bad = 0; // @17
            for (int right = 0; right < n; ++right) { // @18
                if (text[right] - 'a' != c) { // @19
                    ++bad; // @20
                }
                while (bad > 1) { // @22
                    if (text[left] - 'a' != c) { // @23
                        --bad; // @24
                    }
                    ++left; // @26
                }
                best = max(best, min(count[c], right - left + 1)); // @28
            }
        }
        return best; // @31
    }
};
%%
auto a=in.line();
in.range(int(a.size()),1,60);
for(char c:a) in.check(c>='a' && c<='z',"仅允许小写字母。");
return s.maxRepOpt1(a);
