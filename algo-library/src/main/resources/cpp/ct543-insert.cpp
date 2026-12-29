class Solution {
public:
    string customSortString(const string& order, const string& s) { // @5
        vector<int> rank(26); // @6
        for (int i = 0; i < 26; ++i) { // @7
            rank[i] = 26 + i; // @8
        }
        int m = int(order.size()); // @10
        for (int i = 0; i < m; ++i) { // @11
            rank[order[i] - 'a'] = i; // @12
        }
        string a = s; // @14
        int n = int(a.size()); // @15
        for (int i = 1; i < n; ++i) { // @16
            char key = a[i]; // @17
            int j = i; // @18
            while (j > 0 && rank[a[j-1] - 'a'] > rank[key - 'a']) { // @19
                a[j] = a[j-1]; // @20
                --j; // @21
            }
            a[j] = key; // @23
        }
        return a; // @25
    }
};
%%
auto order = in.line();
auto text = in.line();
in.range(int(order.size()), 1, 26);
in.range(int(text.size()), 1, 48);
for (char c : order + text) in.check('a' <= c && c <= 'z', "需要小写字母。");
in.check(set<char>(order.begin(), order.end()).size() == order.size(), "顺序串中不能有重复字母。");
return s.customSortString(order, text);
