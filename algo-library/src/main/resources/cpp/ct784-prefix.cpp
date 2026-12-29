class Solution {
public:
    int equalSubstring(const string& s, const string& target, int maxCost) { // @5
        int n = int(s.size()); // @6
        int best = 0; // @7
        vector<int> prefix(n + 1); // @8
        for (int end = 1; end <= n; ++end) { // @9
            int i = end - 1; // @10
            prefix[end] = prefix[i] + abs(s[i] - target[i]); // @11
            int lo = 0; // @12
            int hi = end; // @13
            while (lo < hi) { // @14
                int mid = (lo + hi) / 2; // @15
                if (prefix[end] - prefix[mid] <= maxCost) { // @16
                    hi = mid; // @17
                } else { // @18
                    lo = mid + 1; // @19
                }
            }
            best = max(best, end - lo); // @22
        }
        return best; // @24
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,48);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,48);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
int c=in.range(in.num(),0,1000000);
in.check(a.size()==b.size(),"请输入等长字符串。");
return s.equalSubstring(a, b, c);
