class Solution {
public:
    int longestRepeatingSubstring(const string& s) { // @5
        int n = int(s.size()); // @6
        int lo = 0, hi = n - 1; // @7
        while (lo < hi) { // @8
            int mid = (lo + hi + 1) / 2; // @9
            unordered_set<string> seen; // @10
            bool found = false; // @11
            for (int i = 0; i + mid <= n; ++i) { // @12
                string part = s.substr(i, mid); // @13
                if (seen.contains(part)) { // @14
                    found = true; // @15
                    break; // @16
                }
                seen.insert(part); // @18
            }
            if (found) { // @20
                lo = mid; // @21
            } else { // @22
                hi = mid - 1; // @23
            }
        }
        return lo; // @26
    }
};
%%
auto a=in.line();
in.range(int(a.size()),1,48);
for(char c:a) in.check(c>='a' && c<='z',"仅允许小写字母。");
return s.longestRepeatingSubstring(a);
