class Solution {
public:
    vector<string> generateParenthesis(int n) { // @5
        vector<string> ans; // @6
        string path; // 空字符串表示还没有选择括号
        dfs(n, 0, 0, path, ans); // @7
        return ans; // @8
    }
private:
    void dfs(int n, int open, int close, string& path, vector<string>& ans) { // @11 path 按引用共享，末尾的字符由本层负责撤销
        if (close == n) { // @12
            ans.push_back(path); // @13 保存当前平衡串的副本
            return; // @14
        }
        if (open < n) { // @16
            path.push_back('('); // @17
            dfs(n, open + 1, close, path, ans); // @18
            path.pop_back(); // @19 撤销一个左括号
        }
        if (close < open) { // @21
            path.push_back(')'); // @22
            dfs(n, open, close + 1, path, ans); // @23
            path.pop_back(); // @24 撤销一个右括号
        }
        return; // @26
    }
};
%%
return s.generateParenthesis(in.range(in.num(), 1, 5));
