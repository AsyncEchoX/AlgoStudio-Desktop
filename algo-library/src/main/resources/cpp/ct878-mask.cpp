class Solution {
public:
    bool canIWin(int maxChoosableInteger, int desiredTotal) { // @5
        int n = maxChoosableInteger; // @6
        if (desiredTotal <= n) { // @7
            return true; // @8
        }
        if (n * (n + 1) / 2 < desiredTotal) { // @10
            return false; // @11
        }
        int size = 1 << n; // @13
        vector<int> win(size); // @14
        for (int mask = size - 1; mask >= 0; --mask) { // @15
            int sum = 0; // @16
            for (int j = 0; j < n; ++j) { // @17
                if ((mask & (1 << j)) != 0) { // @18
                    sum += j + 1; // @19
                }
            }
            if (sum < desiredTotal) { // @22
                for (int j = 0; j < n; ++j) { // @23
                    int bit = 1 << j; // @24
                    if ((mask & bit) == 0 && win[mask | bit] == 0) { // @25
                        win[mask] = 1; // @26
                        break; // @27
                    }
                }
            }
        }
        return win[0] == 1; // @32
    }
};
%%
int a=in.range(in.num(),1,12);
int b=in.range(in.num(),0,300);
return s.canIWin(a, b);
