class Solution {
public:
    string minWindow(const string& s, const string& pattern) { // @5
        int n = int(s.size()); // @6
        int m = int(pattern.size()); // @7
        int best = n + 1; // @8
        int start = 0; // @9
        vector<int> last(m + 1); // @10
        fill(last.begin(), last.end(), -1); // @11
        for (int i = 0; i < n; ++i) { // @12
            last[0] = i; // @13
            for (int j = m; j > 0; --j) { // @14
                if (s[i] == pattern[j - 1]) { // @15
                    last[j] = last[j - 1]; // @16
                }
            }
            if (last[m] >= 0 && i - last[m] + 1 < best) { // @19
                start = last[m]; // @20
                best = i - start + 1; // @21
            }
        }
        if (best > n) { // @24
            return ""; // @25
        }
        return s.substr(start, best); // @27
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,64);
for(char ch:a) in.check(string("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ").find(ch)!=string::npos,"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,32);
for(char ch:b) in.check(string("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ").find(ch)!=string::npos,"请检查字符串字符。");
return s.minWindow(a, b);
