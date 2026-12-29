class Solution {
public:
    vector<int> maxNumber(vector<int>& a, vector<int>& b, int k) { // @5
        int m = int(a.size()); // @6
        int n = int(b.size()); // @7
        vector<vector<string>> prev = vector<vector<string>>(); // @8
        for (int i = 0; i < m + 1; ++i) { // @9
            prev.push_back(vector<string>()); // @10
            for (int j = 0; j < n + 1; ++j) { // @11
                prev[i].push_back(""s); // @12
            }
        }
        for (int size = 1; size < k + 1; ++size) { // @15
            vector<vector<string>> dp = vector<vector<string>>(); // @16
            for (int i = 0; i < m + 1; ++i) { // @17
                dp.push_back(vector<string>()); // @18
                for (int j = 0; j < n + 1; ++j) { // @19
                    dp[i].push_back(""s); // @20
                }
            }
            for (int i = m; i > -1; --i) { // @23
                for (int j = n; j > -1; --j) { // @24
                    if (m + n - i - j < size) { // @25
                        continue; // @26
                    }
                    string best = ""s; // @28
                    if (i < m) { // @29
                        string first = to_string(a[i]) + prev[i + 1][j]; // @30
                        best = first > dp[i + 1][j] ? first : dp[i + 1][j]; // @31
                    }
                    if (j < n) { // @33
                        string second = to_string(b[j]) + prev[i][j + 1]; // @34
                        if (dp[i][j + 1] > best) { // @35
                            best = dp[i][j + 1]; // @36
                        }
                        if (second > best) { // @38
                            best = second; // @39
                        }
                    }
                    dp[i][j] = best; // @42
                }
            }
            prev = dp; // @45
        }
        vector<int> result = vector<int>(k); // @47
        string answer = prev[0][0]; // @48
        for (int i = 0; i < k; ++i) { // @49
            result[i] = static_cast<int>(answer[i]) - static_cast<int>('0'); // @50
        }
        return result; // @52
    }
};
%%
auto a = in.ints();
auto b = in.ints();
auto k = in.num();
in.check(0 <= int(a.size()) && int(a.size()) <= 12, "a 长度应在 0 到 12 之间。"s);
for (int item : a) {
    in.check(0 <= item && item <= 9, "a 每个值应在 0 至 9 之间。"s);
}
in.check(0 <= int(b.size()) && int(b.size()) <= 12, "b 长度应在 0 到 12 之间。"s);
for (int item : b) {
    in.check(0 <= item && item <= 9, "b 每个值应在 0 至 9 之间。"s);
}
in.check(int(a.size()) + int(b.size()) <= 16 && (0 <= k && k <= int(a.size()) + int(b.size())), "两列共至多 16 个数字，k 不能超出总长度。"s);
return s.maxNumber(a, b, k);
