class Solution {
public:
    int maxVowels(const string& s, int k) { // @5
        int n = int(s.size()); // @6
        string vowels = "aeiou"; // @7
        int best = 0; // @8
        vector<int> prefix(n + 1); // @9
        for (int i = 0; i < n; ++i) { // @10
            prefix[i + 1] = prefix[i]; // @11
            if (vowels.find(s[i]) != string::npos) { // @12
                ++prefix[i + 1]; // @13
            }
        }
        for (int l = 0; l <= n - k; ++l) { // @16
            int count = prefix[l + k] - prefix[l]; // @17
            best = max(best, count); // @18
        }
        return best; // @20
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,120);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
int b=in.range(in.num(),1,120);
in.range(b,1,int(a.size()));
return s.maxVowels(a, b);
