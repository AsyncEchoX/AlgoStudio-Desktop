class Solution {
public:
    int minFlipsMonoIncr(const string& s) { // @5
        int n = int(s.size()); // @6
        int zero = 0; // @7
        int one = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            int bit = s[i] - '0'; // @10
            one = min(zero, one) + 1 - bit; // @11
            zero += bit; // @12
        }
        return min(zero, one); // @14
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,120);
for(char ch:a) in.check(string("01").find(ch)!=string::npos,"请检查字符串字符。");
return s.minFlipsMonoIncr(a);
