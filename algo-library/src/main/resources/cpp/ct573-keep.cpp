class Solution {
public:
    vector<vector<string>> suggestedProducts(vector<string>& products, const string& searchWord) { // @5
        int n = int(products.size()); // @6
        vector<vector<string>> out; // @7
        string prefix; // @8
        for (char c : searchWord) { // @9
            prefix += c; // @10
            vector<string> row; // @11
            for (const auto& x : products) { // @12
                if (x.starts_with(prefix)) { // @13
                    row.push_back(x); // @14
                    sort(row.begin(), row.end()); // @15
                    if (row.size() > 3) { // @16
                        row.pop_back(); // @17
                    }
                }
            }
            out.push_back(row); // @21
        }
        return out; // @23
    }
};
%%
auto a = in.words();
auto word = in.line();
in.range(int(a.size()), 1, 24);
set<string> seen;
for (const auto& x : a) {
    in.range(int(x.size()), 1, 12);
    for (char c : x) in.check('a' <= c && c <= 'z', "商品名只含小写字母。");
    in.check(seen.insert(x).second, "商品名应互异。");
}
in.range(int(word.size()), 1, 12);
for (char c : word) in.check('a' <= c && c <= 'z', "搜索词只含小写字母。");
return s.suggestedProducts(a, word);
