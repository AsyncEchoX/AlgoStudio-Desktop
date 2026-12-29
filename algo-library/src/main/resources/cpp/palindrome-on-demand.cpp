class Solution {
public:
    vector<vector<u16string>> partition(const u16string& text) { // @5
        vector<vector<u16string>> ans = vector<vector<u16string>>(); // @6
        vector<u16string> path = vector<u16string>(); // @7
        divide(text, 0, path, ans); // @8
        return ans; // @9
    }

    void divide(const u16string& text, int start, vector<u16string>& path, vector<vector<u16string>>& ans) { // @12
        if (start == int(text.size())) { // @13
            ans.push_back(path); // @14
            return; // @15
        }
        for (int end = start; end < int(text.size()); ++end) { // @17
            int left = start; // @18
            int right = end; // @19
            while (left < right && text[left] == text[right]) { // @20
                left += 1; // @21
                right -= 1; // @22
            }
            if (left >= right) { // @24
                path.push_back(text.substr(start, (end + 1) - start)); // @25
                divide(text, end + 1, path, ans); // @26
                path.pop_back(); // @27
            }
        }
        return; // @30
    }
};
%%
auto text = in.text();
in.check(0 <= int(text.size()) && int(text.size()) <= 7, "text 长度应在 0 到 7 之间。"s);
for (char16_t unitIn : text) {
    in.check(static_cast<int>(unitIn) < 55296 || static_cast<int>(unitIn) > 57343, "每个字符只能占一个 UTF-16 代码单元。"s);
}
return s.partition(text);
