class Solution {
public:
    int maxVowels(const string& s, int k) { // @5
        int n = int(s.size()); // @6
        string vowels = "aeiou"; // @7
        int best = 0; // @8
        int count = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            if (vowels.find(s[i]) != string::npos) { // @11
                ++count; // @12
            }
            if (i >= k && vowels.find(s[i - k]) != string::npos) { // @14
                --count; // @15
            }
            if (i + 1 >= k) { // @17
                best = max(best, count); // @18
            }
        }
        return best; // @21
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,120);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
int b=in.range(in.num(),1,120);
in.range(b,1,int(a.size()));
return s.maxVowels(a, b);
