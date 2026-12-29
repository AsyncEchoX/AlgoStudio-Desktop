class Solution {
public:
    int findCelebrity(vector<vector<int>>& knows) { // @5
        int n = int(knows.size()); // @6
        int who = 0; // @7
        for (int i = 1; i < n; ++i) { // @8
            if (knows[who][i] == 1) { // @9
                who = i; // @10
            }
        }
        for (int i = 0; i < n; ++i) { // @13
            if (i != who && (knows[who][i] == 1 || knows[i][who] == 0)) { // @14
                return -1; // @15
            }
        }
        return who; // @18
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 8 && a[0].size() <= 8 && a.size() == a[0].size(), "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.findCelebrity(a);
