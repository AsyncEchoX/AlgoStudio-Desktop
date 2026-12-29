class Solution {
public:
    int pileBox(const vector<vector<int>>& box) { // @5
        int n = int(box.size()); // @6
        vector<int> dp(n); // @7
        int best = 0; // @8
        for (int round = 1; round <= n; ++round) { // @9
            vector<int> next(n); // @10
            bool changed = false; // @11
            for (int i = 0; i < n; ++i) { // @12
                next[i] = box[i][2]; // @13
                for (int top = 0; top < n; ++top) { // @14
                    if (box[top][0] < box[i][0] && box[top][1] < box[i][1] && box[top][2] < box[i][2]) { // @15
                        next[i] = max(next[i], dp[top] + box[i][2]); // @16
                    }
                }
                changed = changed || next[i] > dp[i]; // @19
                best = max(best, next[i]); // @20
            }
            dp = next; // @22
            if (!changed) { // @23
                break; // @24
            }
        }
        return best; // @27
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,14);
in.range(int(a[0].size()),3,3);
for(const auto& row:a) for(int v:row) in.range(v,1,100);
return s.pileBox(a);
