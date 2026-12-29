class Solution {
public:
    int equalSubstring(const string& s, const string& target, int maxCost) { // @5
        int n = int(s.size()); // @6
        int best = 0; // @7
        int cost = 0; // @8
        int left = 0; // @9
        for (int right = 0; right < n; ++right) { // @10
            cost += abs(s[right] - target[right]); // @11
            while (cost > maxCost) { // @12
                cost -= abs(s[left] - target[left]); // @13
                ++left; // @14
            }
            best = max(best, right - left + 1); // @16
        }
        return best; // @18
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
