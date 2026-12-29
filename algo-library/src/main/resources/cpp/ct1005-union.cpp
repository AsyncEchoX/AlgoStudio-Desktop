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
            while (rep[x] != x) { // @14
                x = rep[x]; // @15
            }
            while (rep[y] != y) { // @17
                y = rep[y]; // @18
            }
            rep[max(x, y)] = min(x, y); // @20
        }
        int n = int(base.size()); // @22
        string out; // @23
        for (int i = 0; i < n; ++i) { // @24
            int z = base[i] - 'a'; // @25
            while (rep[z] != z) { // @26
                z = rep[z]; // @27
            }
            out.push_back(char('a' + z)); // @29
        }
        return out; // @31
    }
};
%%
auto a=in.line(),b=in.line(),t=in.line();
in.check(a.size()==b.size() && regex_match(a,regex("[a-z]{1,40}")) && regex_match(b,regex("[a-z]{1,40}")) && regex_match(t,regex("[a-z]{1,40}")),"字符串格式无效。");
return s.smallestEquivalentString(a,b,t);
