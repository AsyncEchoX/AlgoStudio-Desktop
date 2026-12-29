class Solution {
public:
    int distinctSubseqII(const string& s) { // @5
        int mod = 1000000007; // @6
        vector<int> ends(26); // @7
        int total = 0; // @8
        for (int i = 0; i < int(s.size()); ++i) { // @9
            int c = s[i] - 'a'; // @10
            int fresh = (total + 1) % mod; // @11
            total = (total - ends[c] + mod) % mod; // @12
            ends[c] = fresh; // @13
            total = (total + fresh) % mod; // @14
        }
        return total; // @16
    }
};
%%
auto a = in.line();
in.check(int(a.size()) >= 1 && int(a.size()) <= 80, "请输入 1 至 80 个字母。");
for (char ch : a) in.check(ch >= 'a' && ch <= 'z', "仅允许小写英文字母。");
return s.distinctSubseqII(a);
