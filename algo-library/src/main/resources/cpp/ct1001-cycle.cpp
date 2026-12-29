class Solution {
public:
    int getMaxRepetitions(const string& s1, int n1, const string& s2, int n2) { // @5
        int m = int(s2.size()); // @6
        vector<int> seen(m); // @7
        vector<int> gain(m); // @8
        int pos = 0; // @9
        int used = 0; // @10
        int count = 0; // @11
        while (used < n1) { // @12
            if (seen[pos] > 0) { // @13
                int period = used - (seen[pos] - 1); // @14
                int rounds = (n1 - used) / period; // @15
                count += rounds * (count - gain[pos]); // @16
                used += rounds * period; // @17
            } else { // @18
                seen[pos] = used + 1; // @19
                gain[pos] = count; // @20
            }
            if (used < n1) { // @22
                for (int i = 0; i < int(s1.size()); ++i) { // @23
                    if (s1[i] == s2[pos]) { // @24
                        ++pos; // @25
                        if (pos == m) { // @26
                            pos = 0; // @27
                            ++count; // @28
                        }
                    }
                }
                ++used; // @32
            }
        }
        return count / n2; // @35
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,32);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
int b=in.range(in.num(),1,1000000);
auto c=in.line(); in.range(int(c.size()),1,32);
for(char ch:c) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
int d=in.range(in.num(),1,1000000);
return s.getMaxRepetitions(a, b, c, d);
