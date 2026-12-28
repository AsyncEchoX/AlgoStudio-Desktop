class Solution {
public:
    vector<string> generateParenthesis(int n) { // @5
        vector<vector<string>> dp; // @6
        dp.push_back({""}); // @7
        for (int pairs = 1; pairs <= n; pairs++) { // @8
            vector<string> row; // @9
            for (int inside = pairs - 1; inside >= 0; inside--) { // @10
                int outside = pairs - 1 - inside; // @11
                for (const string& a : dp[inside]) { // @12
                    for (const string& b : dp[outside]) { // @13
                        string text = "(" + a + ")" + b; // @14
                        row.push_back(text); // @15
                    }
                }
            }
            dp.push_back(row); // @19
        }
        return dp[n]; // @21
    }
};
%%
return s.generateParenthesis(in.range(in.num(), 1, 5));
