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
        int i = 0; // @13
        while (i < n) { // @14
            int j = i + 1; // @15
            while (j < n && text[j] == text[i]) { // @16
                ++j; // @17
            }
            int end = j + 1; // @19
            while (end < n && text[end] == text[i]) { // @20
                ++end; // @21
            }
            int total = count[text[i] - 'a']; // @23
            best = max(best, min(total, end - i)); // @24
            i = j; // @25
        }
        return best; // @27
    }
};
%%
auto a=in.line();
in.range(int(a.size()),1,60);
for(char c:a) in.check(c>='a' && c<='z',"仅允许小写字母。");
return s.maxRepOpt1(a);
