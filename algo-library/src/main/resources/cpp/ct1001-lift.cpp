class Solution {
public:
    int getMaxRepetitions(const string& s1, int n1, const string& s2, int n2) { // @5
        int m = int(s2.size()); // @6
        vector<int> jump(m); // @7
        vector<int> gain(m); // @8
        for (int start = 0; start < m; ++start) { // @9
            int pos = start; // @10
            int count = 0; // @11
            for (int i = 0; i < int(s1.size()); ++i) { // @12
                if (s1[i] == s2[pos]) { // @13
                    ++pos; // @14
                    if (pos == m) { // @15
                        pos = 0; // @16
                        ++count; // @17
                    }
                }
            }
            jump[start] = pos; // @21
            gain[start] = count; // @22
        }
        int left = n1; // @24
        int pos = 0; // @25
        int count = 0; // @26
        while (left > 0) { // @27
            if ((left & 1) == 1) { // @28
                count += gain[pos]; // @29
                pos = jump[pos]; // @30
            }
            vector<int> next(m); // @32
            vector<int> extra(m); // @33
            for (int i = 0; i < m; ++i) { // @34
                next[i] = jump[jump[i]]; // @35
                extra[i] = gain[i] + gain[jump[i]]; // @36
            }
            jump = next; // @38
            gain = extra; // @39
            left >>= 1; // @40
        }
        return count / n2; // @42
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
