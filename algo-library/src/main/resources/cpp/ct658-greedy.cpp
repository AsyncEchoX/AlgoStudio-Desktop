class Solution {
public:
    string largestMultipleOfThree(const vector<int>& digits) { // @5
        int n = int(digits.size()); // @6
        vector<int> count(10); // @7
        int rem = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            int x = digits[i]; // @10
            ++count[x]; // @11
            rem = (rem + x) % 3; // @12
        }
        if (rem != 0) { // @14
            int kind = rem; // @15
            int need = 1; // @16
            if (count[rem] + count[rem + 3] + count[rem + 6] == 0) { // @17
                kind = 3 - rem; // @18
                need = 2; // @19
            }
            for (int x = kind; x <= 9; x += 3) { // @21
                while (need > 0 && count[x] > 0) { // @22
                    --count[x]; // @23
                    --need; // @24
                }
            }
        }
        string ans; // @28
        for (int x = 9; x >= 0; --x) { // @29
            for (int i = 0; i < count[x]; ++i) { // @30
                ans.push_back(char('0' + x)); // @31
            }
        }
        if (!ans.empty() && ans[0] == '0') { // @34
            return "0"; // @35
        }
        return ans; // @37
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,18);
for(int z:a) in.range(z,0,9);
return s.largestMultipleOfThree(a);
