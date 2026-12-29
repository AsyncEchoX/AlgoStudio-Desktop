class Solution {
public:
    string minInteger(string s, int k) { // @5
        int n = int(s.size()); // @6
        string a = s; // @7
        for (int i = 0; i < n; ++i) { // @8
            int p = i; // @9
            int right = min(n, i + k + 1); // @10
            for (int j = i + 1; j < right; ++j) { // @11
                if (a[j] < a[p]) { // @12
                    p = j; // @13
                }
            }
            while (p > i) { // @16
                char t = a[p]; // @17
                a[p] = a[p - 1]; // @18
                a[p - 1] = t; // @19
                p -= 1; // @20
                k -= 1; // @21
            }
        }
        return a; // @24
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[1-9][0-9]{0,23}")),"输入数字串无效。");
return s.minInteger(t,in.range(in.num(),0,1000000000));
