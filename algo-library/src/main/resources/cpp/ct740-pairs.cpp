class Solution {
public:
    bool canConstruct(const string& s, int k) { // @5
        int n = int(s.size()); // @6
        if (k > n) { // @7
            return false; // @8
        }
        vector<int> freq(26); // @10
        for (int i = 0; i < n; ++i) { // @11
            int c = s[i] - 'a'; // @12
            ++freq[c]; // @13
        }
        int odd = 0; // @15
        for (int c = 0; c < 26; ++c) { // @16
            odd += freq[c] % 2; // @17
        }
        return odd <= k; // @19
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,64);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
int b=in.range(in.num(),1,80);
return s.canConstruct(a, b);
