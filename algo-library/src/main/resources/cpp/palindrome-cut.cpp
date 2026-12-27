class Solution {
public:
    vector<vector<u16string>> partition(const u16string& s) { // @5 按 UTF-16 单元处理，中文单字占一格
        int n = int(s.size()); // @6
        vector<vector<char>> pal(n, vector<char>(n, false)); // @7 闭区间是否为回文
        for (int i = n - 1; i >= 0; --i) { // @8
            for (int j = i; j < n; ++j) { // @9
                pal[i][j] = s[i] == s[j] && (j - i < 2 || pal[i+1][j-1]); // @10
            }
        }
        vector<vector<u16string>> ans; // @13
        vector<u16string> path; // 记录已经划分的各段
        dfs(s, 0, pal, path, ans); // @14
        return ans; // @15
    }
private:
    void dfs(const u16string& s, int start, const vector<vector<char>>& pal, vector<u16string>& path, vector<vector<u16string>>& ans) { // @18
        if (start == int(s.size())) { // @19
            ans.push_back(path); // @20
            return; // @21
        }
        for (int end = start; end < int(s.size()); ++end) { // @23
            if (!pal[start][end]) continue; // @24
            path.push_back(s.substr(start, end - start + 1)); // @25 substr 的第二个参数是长度，要计入闭区间右端
            dfs(s, end + 1, pal, path, ans); // @26
            path.pop_back(); // @27 撤销这一段
        }
        return; // @29
    }
};
%%
auto text = in.text();
in.check(text.size() <= 7, "字符串最多 7 个字符");
for (char16_t ch : text) in.check(ch < 0xD800 || ch > 0xDFFF, "请使用单 UTF-16 单元字符");
return s.partition(text);
