class Solution {
public:
    bool canConstruct(const string& s, int k) { // @5
        int n = int(s.size()); // @6
        if (k > n) { // @7
            return false; // @8
        }
        int mask = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            int c = s[i] - 'a'; // @12
            mask ^= 1 << c; // @13
        }
        int remain = k; // @15
        while (remain > 0 && mask != 0) { // @16
            mask &= mask - 1; // @17
            --remain; // @18
        }
        return mask == 0; // @20
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,64);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
int b=in.range(in.num(),1,80);
return s.canConstruct(a, b);
