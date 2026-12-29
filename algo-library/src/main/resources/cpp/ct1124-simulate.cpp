class Solution {
public:
    int calculate(const string& s) { // @5
        int n=s.size(); // @6
        int x=1; // @7
        int y=0; // @8
        for (int i=0;i<n;i++) { // @9
            if (s[i]=='A') { // @10
                x=2*x+y; // @11
            } else { // @12
                y=2*y+x; // @13
            }
        }
        return x+y; // @16
    }
};
%%
string s0=in.line(); in.check(regex_match(s0,regex("[AB]{0,10}")),"请输入至多十个 A 或 B。"); return s.calculate(s0);
