class Solution {
public:
    template<class Char> // 允许传入 string 或 u16string，索引采用传入字符串的单元
    vector<int> partitionLabels(const basic_string<Char>& s) { // @5
        unordered_map<Char, int> last; // @6
        for (int i = 0; i < int(s.size()); ++i) { // @7
            last[s[i]] = i; // @8
        }
        vector<int> ans; // @10
        int start = 0, end = 0; // @11
        for (int i = 0; i < int(s.size()); ++i) { // @12
            end = max(end, last[s[i]]); // @13
            if (i == end) { // @14
                ans.push_back(i - start + 1); // @15
                start = i + 1; // @16
            }
        }
        return ans; // @19
    }
};
%%
auto text = in.text();
in.check(text.size() <= 128, "最多 128 个 UTF-16 单元");
return s.partitionLabels(text);
