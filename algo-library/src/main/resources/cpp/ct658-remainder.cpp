class Solution {
public:
    string largestMultipleOfThree(const vector<int>& digits) { // @5
        int n = int(digits.size()); // @6
        vector<int> a = digits; // @7
        sort(a.begin(), a.end()); // @8
        vector<string> dp = {"", "-", "-"}; // @9
        for (int i = n - 1; i >= 0; --i) { // @10
            vector<string> next = dp; // @11
            for (int r = 0; r < 3; ++r) { // @12
                if (dp[r] != "-") { // @13
                    int to = (r + a[i]) % 3; // @14
                    string candidate = dp[r] + char('0' + a[i]); // @15
                    const string& old = next[to]; // @16
                    bool larger = candidate.size() == old.size() && candidate > old; // @17
                    if (old == "-" || candidate.size() > old.size() || larger) { // @18
                        next[to] = candidate; // @19
                    }
                }
            }
            dp.swap(next); // @23
        }
        string ans = dp[0]; // @25
        if (int(ans.size()) > 0 && ans[0] == '0') { // @26
            return "0"; // @27
        }
        return ans; // @29
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,18);
for(int z:a) in.range(z,0,9);
return s.largestMultipleOfThree(a);
