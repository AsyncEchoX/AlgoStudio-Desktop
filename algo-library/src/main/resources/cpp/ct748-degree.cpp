class Solution {
public:
    int findCelebrity(vector<vector<int>>& knows) { // @5
        int n = int(knows.size()); // @6
        vector<int> incoming(n); // @7
        vector<int> outgoing(n); // @8
        for (int i = 0; i < n; ++i) { // @9
            for (int j = 0; j < n; ++j) { // @10
                if (i != j && knows[i][j] == 1) { // @11
                    incoming[j] += 1; // @12
                    outgoing[i] += 1; // @13
                }
            }
        }
        for (int i = 0; i < n; ++i) { // @17
            if (incoming[i] == n - 1 && outgoing[i] == 0) { // @18
                return i; // @19
            }
        }
        return -1; // @22
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 8 && a[0].size() <= 8 && a.size() == a[0].size(), "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.findCelebrity(a);
