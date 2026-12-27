class Solution {
public:
    const array<string, 10> map = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"}; // @5,6 数字对应的所有字母，0 和 1 不参与
    vector<string> letterCombinations(const string& digits) { // @8
        vector<string> ans; // @9
        if (!digits.empty()) { // @10
            string path(digits.size(), ' '); // 先开好固定长度，每层只写自己的位置
            dfs(digits, 0, path, ans); // @11
        }
        return ans; // @13
    }
private:
    void dfs(const string& digits, int i, string& path, vector<string>& ans) { // @16
        if (i == int(digits.size())) { // @17
            ans.push_back(path); // @18 将填满的字符串拷贝到结果
            return; // @19
        }
        const string& letters = map[digits[i] - '0']; // @21 数字字符减去 '0' 得到按键下标
        for (char ch : letters) { // @22
            path[i] = ch; // @23
            dfs(digits, i + 1, path, ans); // @24
        }
        return; // @26
    }
};
%%
auto digits = in.line();
in.check(digits.size() <= 3 && digits.find_first_not_of("23456789") == string::npos, "仅支持 2～9，最多 3 位");
return s.letterCombinations(digits);
