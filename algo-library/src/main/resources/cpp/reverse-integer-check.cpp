class Solution {
public:
    int reverse(int x) { // @5
        int ans = 0; // @6
        while (x != 0) { // @7
            int digitValue = x % 10; // @8
            x = x / 10; // @9
            if (ans > 214748364 || ans == 214748364 && digitValue > 7) { // @10
                return 0; // @11
            }
            if (ans < -214748364 || ans == -214748364 && digitValue < -8) { // @13
                return 0; // @14
            }
            ans = ans * 10 + digitValue; // @16
        }
        return ans; // @18
    }
};
%%
auto x = in.num();
return s.reverse(x);
