class Solution {
public:
    string smallestEquivalentString(string s1, string s2, string base) { // @5
        int m = int(s1.size()); // @6
        vector<int> rep(26); // @7
        for (int i = 0; i < 26; ++i) { // @8
            rep[i] = i; // @9
        }
        for (int i = 0; i < m; ++i) { // @11
            int x = s1[i] - 'a'; // @12
            int y = s2[i] - 'a'; // @13
            int hi = max(rep[x], rep[y]); // @14
            int lo = min(rep[x], rep[y]); // @15
            for (int j = 0; j < 26; ++j) { // @16
                if (rep[j] == hi) { // @17
                    rep[j] = lo; // @18
                }
            }
        }
        int n = int(base.size()); // @22
        string out; // @23
        for (int i = 0; i < n; ++i) { // @24
            int z = base[i] - 'a'; // @25
            z = rep[z]; // @26
            out.push_back(char('a' + z)); // @27
        }
        return out; // @29
    }
};
%%
auto a=in.line(),b=in.line(),t=in.line();
in.check(a.size()==b.size() && regex_match(a,regex("[a-z]{1,40}")) && regex_match(b,regex("[a-z]{1,40}")) && regex_match(t,regex("[a-z]{1,40}")),"字符串格式无效。");
return s.smallestEquivalentString(a,b,t);
