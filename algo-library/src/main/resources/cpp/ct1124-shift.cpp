class Solution {
public:
    int calculate(const string& s) { // @5
        int n=s.size(); // @6
        int total=1<<n; // @7
        return total; // @8
    }
};
%%
string s0=in.line(); in.check(regex_match(s0,regex("[AB]{0,10}")),"请输入至多十个 A 或 B。"); return s.calculate(s0);
