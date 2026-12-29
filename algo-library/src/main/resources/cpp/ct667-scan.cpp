class Solution {
public:
    vector<int> shortestToChar(const string& s, const string& c) { // @5
        int n = int(s.size()); // @6
        vector<int> dist(n); // @7
        int last = -n; // @8
        for (int i = 0; i < n; ++i) { // @9
            if (s[i] == c[0]) { // @10
                last = i; // @11
            }
            dist[i] = i - last; // @13
        }
        last = 2 * n; // @15
        for (int i = n - 1; i >= 0; --i) { // @16
            if (s[i] == c[0]) { // @17
                last = i; // @18
            }
            dist[i] = min(dist[i], last - i); // @20
        }
        return dist; // @22
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,48);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,1);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
in.check(a.find(b)!=string::npos,"目标字符必须已出现。");
return s.shortestToChar(a, b);
