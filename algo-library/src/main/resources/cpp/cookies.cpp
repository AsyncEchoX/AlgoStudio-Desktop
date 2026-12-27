class Solution {
public:
    int findContentChildren(vector<int>& g, vector<int>& s) { // @5 两个数组都允许原地排序
        sort(g.begin(), g.end()); // @6
        sort(s.begin(), s.end()); // @7
        int i = 0; // @8
        for (int j = 0; j < int(s.size()) && i < int(g.size()); ++j) { // @9
            if (s[j] >= g[i]) { // @10
                ++i; // @11
            }
        }
        return i; // @14
    }
};
%%
auto g = in.ints();
auto a = in.ints();
for (int x : g) in.check(x > 0, "胃口必须是正整数");
for (int x : a) in.check(x > 0, "尺寸必须是正整数");
return s.findContentChildren(g, a);
