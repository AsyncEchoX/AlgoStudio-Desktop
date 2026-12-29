class Solution {
public:
    int minDeletions(const string& s) { // @5
        int n = int(s.size()); // @6
        vector<int> freq(26); // @7
        for (int i = 0; i < n; ++i) { // @8
            int x = s[i] - 'a'; // @9
            ++freq[x]; // @10
        }
        int total = 0; // @12
        vector<int> bucket(n + 1); // @13
        for (int i = 0; i < 26; ++i) { // @14
            ++bucket[freq[i]]; // @15
        }
        for (int f = n; f > 0; --f) { // @17
            if (bucket[f] > 1) { // @18
                int extra = bucket[f] - 1; // @19
                bucket[f] = 1; // @20
                bucket[f - 1] += extra; // @21
                total += extra; // @22
            }
        }
        return total; // @25
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,120);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.minDeletions(a);
