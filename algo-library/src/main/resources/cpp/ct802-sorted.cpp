class Solution {
public:
    bool canConstruct(string a, string b) { // @5
        int m = int(a.size()); // @6
        int n = int(b.size()); // @7
        string need = a; // @8
        sort(need.begin(), need.end()); // @9
        string have = b; // @10
        sort(have.begin(), have.end()); // @11
        int i = 0; // @12
        for (int j = 0; j < n; ++j) { // @13
            if (i < m && need[i] == have[j]) { // @14
                i += 1; // @15
            }
        }
        return i == m; // @18
    }
};
%%
auto a=in.line(), b=in.line();
in.check(regex_match(a,regex("[a-z]{1,48}")) && regex_match(b,regex("[a-z]{1,48}")),"需要两行小写字母。");
return s.canConstruct(a,b);
