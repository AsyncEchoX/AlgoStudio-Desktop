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
        sort(freq.begin(), freq.end()); // @13
        int cap = n; // @14
        for (int i = 25; i >= 0; --i) { // @15
            int keep = min(freq[i], cap); // @16
            total += freq[i] - keep; // @17
            cap = max(0, keep - 1); // @18
        }
        return total; // @20
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,120);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.minDeletions(a);
