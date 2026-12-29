class Solution {
public:
    int numKLenSubstrNoRepeats(string s, int k) { // @5
        int n = int(s.size()); // @6
        int ans = 0; // @7
        vector<int> freq(26); // @8
        int kinds = 0; // @9
        for (int r = 0; r < n; ++r) { // @10
            int x = s[r] - 'a'; // @11
            freq[x] += 1; // @12
            if (freq[x] == 1) { // @13
                kinds += 1; // @14
            }
            if (r >= k) { // @16
                int y = s[r - k] - 'a'; // @17
                freq[y] -= 1; // @18
                if (freq[y] == 0) { // @19
                    kinds -= 1; // @20
                }
            }
            if (kinds == k) { // @23
                ans += 1; // @24
            }
        }
        return ans; // @27
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[a-z]{1,48}")),"输入小写字母串。");
int k=in.range(in.num(),1,10000);
return s.numKLenSubstrNoRepeats(t,k);
