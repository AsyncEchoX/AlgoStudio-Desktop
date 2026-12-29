class Solution {
public:
    vector<vector<string>> suggestedProducts(vector<string>& products, const string& searchWord) { // @5
        int n = int(products.size()); // @6
        auto a = products; // @7
        sort(a.begin(), a.end()); // @8
        vector<vector<string>> out; // @9
        string prefix; // @10
        for (char c : searchWord) { // @11
            prefix += c; // @12
            vector<string> row; // @13
            int lo = 0; // @14
            int hi = n; // @15
            while (lo < hi) { // @16
                int mid = (lo + hi) / 2; // @17
                if (a[mid] < prefix) { // @18
                    lo = mid + 1; // @19
                }
                else { // @21
                    hi = mid; // @22
                }
            }
            while (lo < n && row.size() < 3) { // @25
                if (!a[lo].starts_with(prefix)) { // @26
                    break; // @27
                }
                row.push_back(a[lo]); // @29
                lo += 1; // @30
            }
            out.push_back(row); // @32
        }
        return out; // @34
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
