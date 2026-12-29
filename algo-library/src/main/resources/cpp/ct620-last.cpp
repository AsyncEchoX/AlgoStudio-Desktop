class Solution {
public:
    int numberOfSubstrings(const string& s) { // @5
        int n = int(s.size()); // @6
        int total = 0; // @7
        vector<int> last(3, -1); // @8
        for (int r = 0; r < n; ++r) { // @9
            int c = s[r] - 'a'; // @10
            last[c] = r; // @11
            int limit = min(last[0], min(last[1], last[2])); // @12
            total += limit + 1; // @13
        }
        return total; // @15
    }
};
%%
auto a=in.line(); in.range(int(a.size()),3,60);
for(char ch:a) in.check(string("abc").find(ch)!=string::npos,"请检查字符串字符。");
return s.numberOfSubstrings(a);
