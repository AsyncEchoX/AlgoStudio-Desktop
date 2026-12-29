class Solution {
public:
    string longestDiverseString(int a, int b, int c) { // @5
        vector<int> left = {a, b, c}; // @6
        string letters = "abc"; // @7
        string ans = ""; // @8
        vector<int> stride = {1, a + 1, (a + 1) * (b + 1)}; // @9
        int size = stride[2] * (c + 1); // @10
        vector<vector<int>> dp(size, vector<int>(7)); // @11
        for (int id = 1; id < size; ++id) { // @12
            for (int tail = 0; tail < 7; ++tail) { // @13
                for (int i = 0; i < 3; ++i) { // @14
                    int count = id / stride[i] % (left[i] + 1); // @15
                    if (count > 0 && tail != 2 * i + 1) { // @16
                        int next = 2 * i; // @17
                        if (tail == 2 * i) { // @18
                            ++next; // @19
                        }
                        dp[id][tail] = max(dp[id][tail], 1 + dp[id - stride[i]][next]); // @21
                    }
                }
            }
        }
        int id = size - 1; // @26
        int tail = 6; // @27
        while (dp[id][tail] > 0) { // @28
            int pick = -1; // @29
            for (int i = 0; i < 3; ++i) { // @30
                if (left[i] > 0 && tail != 2 * i + 1) { // @31
                    int next = 2 * i; // @32
                    if (tail == 2 * i) { // @33
                        ++next; // @34
                    }
                    bool optimal = 1 + dp[id - stride[i]][next] == dp[id][tail]; // @36
                    if (optimal && (pick < 0 || left[i] > left[pick])) { // @37
                        pick = i; // @38
                    }
                }
            }
            if (tail == 2 * pick) { // @42
                ++tail; // @43
            } else { // @44
                tail = 2 * pick; // @45
            }
            ans += letters[pick]; // @47
            --left[pick]; // @48
            id -= stride[pick]; // @49
        }
        return ans; // @51
    }
};
%%
int a=in.range(in.num(),0,12);
int b=in.range(in.num(),0,12);
int c=in.range(in.num(),0,12);
in.check(a+b+c>0,"至少一个字母可用。");
return s.longestDiverseString(a, b, c);
