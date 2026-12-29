class Solution {
public:
    int translateNum(int num) { // @5
        string text = to_string(num); // @6
        vector<int> dp = vector<int>(int(text.size()) + 1); // @7
        dp[0] = 1; // @8
        dp[1] = 1; // @9
        for (int i = 2; i < int(text.size()) + 1; ++i) { // @10
            dp[i] = dp[i - 1]; // @11
            int pair = (text[i - 2] - '0') * 10 + (text[i - 1] - '0'); // @12
            if (10 <= pair && pair <= 25) { // @13
                dp[i] += dp[i - 2]; // @14
            }
        }
        return dp[int(text.size())]; // @17
    }
};
%%
auto num = in.num();
in.check(0 <= num && num <= 2147483647, "num 取值为 0 至 2147483647。"s);
return s.translateNum(num);
