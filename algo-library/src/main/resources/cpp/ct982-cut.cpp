class Solution {
public:
    int minFlipsMonoIncr(const string& s) { // @5
        int n = int(s.size()); // @6
        int cost = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            if (s[i] == '0') { // @9
                ++cost; // @10
            }
        }
        int best = cost; // @13
        for (int i = 0; i < n; ++i) { // @14
            if (s[i] == '1') { // @15
                ++cost; // @16
            } else { // @17
                --cost; // @18
            }
            best = min(best, cost); // @20
        }
        return best; // @22
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,120);
for(char ch:a) in.check(string("01").find(ch)!=string::npos,"请检查字符串字符。");
return s.minFlipsMonoIncr(a);
