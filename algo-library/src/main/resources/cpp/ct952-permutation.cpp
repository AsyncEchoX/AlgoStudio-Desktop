class Solution {
public:
    int numDupDigitsAtMostN(int n) { // @5
        string digits = to_string(n); // @6
        int m = int(digits.size()); // @7
        int unique = 0; // @8
        int count = 9; // @9
        for (int size = 1; size < m; ++size) { // @10
            unique += count; // @11
            count *= 10 - size; // @12
        }
        vector<int> used(10); // @14
        for (int i = 0; i < m; ++i) { // @15
            int top = digits[i] - '0'; // @16
            int ways = 1; // @17
            for (int j = i + 1; j < m; ++j) { // @18
                ways *= 10 - j; // @19
            }
            int first = i == 0 ? 1 : 0; // @21
            for (int d = first; d < top; ++d) { // @22
                if (used[d] == 0) { // @23
                    unique += ways; // @24
                }
            }
            if (used[top] != 0) { // @27
                break; // @28
            }
            used[top] = 1; // @30
            if (i == m - 1) { // @31
                ++unique; // @32
            }
        }
        return n - unique; // @35
    }
};
%%
int a=in.range(in.num(),1,1000000000);
return s.numDupDigitsAtMostN(a);
