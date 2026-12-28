class Solution {
public:
    int minDistance(const u16string& a, const u16string& b) { // @5
        int m = int(a.size()), n = int(b.size()); // @6
        vector<vector<int>> memo(m+1, vector<int>(n+1)); // @7
        for (auto& row : memo) fill(row.begin(),row.end(),-1); // @8
        return solve(a,b,m,n,memo); // @9
    }
    int solve(const u16string& a, const u16string& b, int i, int j, vector<vector<int>>& memo) { // @11
        if (memo[i][j] >= 0) { // @12
            return memo[i][j]; // @13
        }
        int ans; // @15
        if (i == 0 || j == 0) { // @16
            ans = i + j; // @17
        } else if (a[i-1] == b[j-1]) { // @18
            ans = solve(a,b,i-1,j-1,memo); // @19
        } else { // @20
            int up = solve(a,b,i-1,j,memo); // @21
            int left = solve(a,b,i,j-1,memo); // @22
            int diag = solve(a,b,i-1,j-1,memo); // @23
            ans = 1 + min(diag, min(up, left)); // @24
        }
        memo[i][j] = ans; // @26
        return ans; // @27
    }
};
%%
auto a = in.text();
in.check(a.size() <= 15, "字符串最多 15 个字符");
for (char16_t ch : a) in.check(ch < 0xD800 || ch > 0xDFFF, "请使用单 UTF-16 单元字符");
auto b = in.text();
in.check(b.size() <= 15, "字符串最多 15 个字符");
for (char16_t ch : b) in.check(ch < 0xD800 || ch > 0xDFFF, "请使用单 UTF-16 单元字符");
return s.minDistance(a, b);
