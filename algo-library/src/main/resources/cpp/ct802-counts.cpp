class Solution {
public:
    bool canConstruct(string a, string b) { // @5
        int m = int(a.size()); // @6
        int n = int(b.size()); // @7
        vector<int> stock(26); // @8
        for (int j = 0; j < n; ++j) { // @9
            int idx = b[j] - 'a'; // @10
            stock[idx] += 1; // @11
        }
        for (int i = 0; i < m; ++i) { // @13
            int idx = a[i] - 'a'; // @14
            stock[idx] -= 1; // @15
            if (stock[idx] < 0) { // @16
                return false; // @17
            }
        }
        return true; // @20
    }
};
%%
auto a=in.line(), b=in.line();
in.check(regex_match(a,regex("[a-z]{1,48}")) && regex_match(b,regex("[a-z]{1,48}")),"需要两行小写字母。");
return s.canConstruct(a,b);
