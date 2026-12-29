class Solution {
public:
    int longestRepeatingSubstring(const string& s) { // @5
        int n = int(s.size()); // @6
        int best = 0; // @7
        for (int gap = 1; gap < n; ++gap) { // @8
            int run = 0; // @9
            for (int i = gap; i < n; ++i) { // @10
                if (s[i] == s[i - gap]) { // @11
                    ++run; // @12
                    best = max(best, run); // @13
                } else { // @14
                    run = 0; // @15
                }
            }
        }
        return best; // @19
    }
};
%%
auto a=in.line();
in.range(int(a.size()),1,48);
for(char c:a) in.check(c>='a' && c<='z',"仅允许小写字母。");
return s.longestRepeatingSubstring(a);
