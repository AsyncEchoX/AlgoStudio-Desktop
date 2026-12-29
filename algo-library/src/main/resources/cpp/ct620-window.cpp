class Solution {
public:
    int numberOfSubstrings(const string& s) { // @5
        int n = int(s.size()); // @6
        int total = 0; // @7
        vector<int> count(3); // @8
        int left = 0; // @9
        for (int r = 0; r < n; ++r) { // @10
            int c = s[r] - 'a'; // @11
            ++count[c]; // @12
            while (count[0] > 0 && count[1] > 0 && count[2] > 0) { // @13
                int out = s[left] - 'a'; // @14
                --count[out]; // @15
                ++left; // @16
            }
            total += left; // @18
        }
        return total; // @20
    }
};
%%
auto a=in.line(); in.range(int(a.size()),3,60);
for(char ch:a) in.check(string("abc").find(ch)!=string::npos,"请检查字符串字符。");
return s.numberOfSubstrings(a);
