class Solution {
public:
    int minimumTotal(vector<vector<int>>& triangle) { // @5
        int n = int(triangle.size()); // @6
        vector<int> dp = vector<int>(n); // @7
        dp[0] = triangle[0][0]; // @8
        for (int i = 1; i < n; ++i) { // @9
            for (int j = i; j > -1; --j) { // @10
                if (j == i) { // @11
                    dp[j] = dp[j - 1]; // @12
                } else { // @13
                    if (j > 0) { // @14
                        dp[j] = std::min(dp[j], dp[j - 1]); // @15
                    }
                }
                dp[j] += triangle[i][j]; // @18
            }
        }
        int best = dp[0]; // @21
        for (int value : dp) { // @22
            best = std::min(best, value); // @23
        }
        return best; // @25
    }
};
%%
string rowText=in.line();
vector<vector<int>> triangle;
for (size_t start=0; start<rowText.size();) {
    size_t pos=rowText.find("；",start);
    if (pos==string::npos) break;
    rowText.replace(pos,3,";");
    start=pos+1;
}
if (rowText!="[]") {
    size_t beginIn=0;
    for (size_t endIn=0;endIn<=rowText.size();endIn++) {
        if (endIn==rowText.size() || rowText[endIn]==';') {
            auto row=in.numbers(rowText.substr(beginIn,endIn-beginIn));
            in.check(!row.empty() && row.size()<=64 && triangle.size()<64,"每行应有 1 至 64 个整数，最多 64 行。");
            triangle.push_back(row);
            beginIn=endIn+1;
        }
    }
}
in.check(1 <= int(triangle.size()) && int(triangle.size()) <= 12, "三角形需要 1 至 12 行。"s);
for (int r = 0; r < int(triangle.size()); ++r) {
    in.check(int(triangle[r].size()) == r + 1, "第 i 行必须有 i 项。"s);
    for (int valueIn : triangle[r]) {
        in.check(-10000 <= valueIn && valueIn <= 10000, "数字绝对值不能超过 10000。"s);
    }
}
return s.minimumTotal(triangle);
