class Solution {
public:
    int minDeletionSize(const vector<string>& a) { // @5
        int rows = a.size(); // @6
        int cols = a[0].size(); // @7
        int ans = 0; // @8
        vector<int> bad(cols); // @9
        for (int r=1;r<rows;r++) { // @10
            for (int c=0;c<cols;c++) { // @11
                if (!bad[c] && a[r-1][c]>a[r][c]) { // @12
                    bad[c] = true; // @13
                    ans++; // @14
                }
            }
        }
        return ans; // @18
    }
};
%%
auto a=in.words();
in.check(!a.empty() && a.size()<=16,"需要 1 至 16 个字符串。");
for(const auto& w:a) in.check(w.size()==a[0].size() && !w.empty() && w.size()<=24 && all_of(w.begin(),w.end(),[](char c){return c>='a' && c<='z';}),"每个字符串等长且为 1 至 24 个小写字母。");
return s.minDeletionSize(a);
