class Solution {
public:
    int numKLenSubstrNoRepeats(string s, int k) { // @5
        int n = int(s.size()); // @6
        int ans = 0; // @7
        vector<int> last(26); // @8
        int left = 0; // @9
        for (int r = 0; r < n; ++r) { // @10
            int x = s[r] - 'a'; // @11
            left = max(left, last[x]); // @12
            last[x] = r + 1; // @13
            if (r - left + 1 >= k) { // @14
                ans += 1; // @15
            }
        }
        return ans; // @18
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[a-z]{1,48}")),"输入小写字母串。");
int k=in.range(in.num(),1,10000);
return s.numKLenSubstrNoRepeats(t,k);
