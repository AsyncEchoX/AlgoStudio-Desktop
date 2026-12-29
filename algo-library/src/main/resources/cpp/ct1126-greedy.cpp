class Solution {
public:
    string longestDiverseString(int a, int b, int c) { // @5
        vector<int> left = {a, b, c}; // @6
        string letters = "abc"; // @7
        string out; // @8
        int last = -1; // @9
        int run = 0; // @10
        bool more = true; // @11
        while (more) { // @12
            int pick = -1; // @13
            for (int i = 0; i < 3; ++i) { // @14
                bool allowed = left[i] > 0 && (last != i || run < 2); // @15
                if (allowed && (pick < 0 || left[i] > left[pick])) { // @16
                    pick = i; // @17
                }
            }
            more = pick >= 0; // @20
            if (more) { // @21
                if (last != pick) { // @22
                    run = 0; // @23
                }
                ++run; // @25
                last = pick; // @26
                out += letters[pick]; // @27
                --left[pick]; // @28
            }
        }
        return out; // @31
    }
};
%%
int a=in.range(in.num(),0,12);
int b=in.range(in.num(),0,12);
int c=in.range(in.num(),0,12);
in.check(a+b+c>0,"至少一个字母可用。");
return s.longestDiverseString(a, b, c);
