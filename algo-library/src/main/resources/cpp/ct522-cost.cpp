class Solution {
public:
    int minJump(vector<int>& jump) { // @5
        int n = int(jump.size()); // @6
        vector<int> cost(n + 1); // @7
        fill(cost.begin(), cost.end(), n + 1); // @8
        cost[n] = 0; // @9
        for (int r = 0; r < n; ++r) { // @10
            bool changed = false; // @11
            for (int i = 0; i < n; ++i) { // @12
                int right = min(n, i + jump[i]); // @13
                int best = 1 + cost[right]; // @14
                for (int j = 0; j < i; ++j) { // @15
                    best = min(best, 1 + cost[j]); // @16
                }
                if (best < cost[i]) { // @18
                    cost[i] = best; // @19
                    changed = true; // @20
                }
            }
            if (!changed) { // @23
                break; // @24
            }
        }
        return cost[0]; // @27
    }
};
%%
auto a = in.ints();
in.range(int(a.size()), 1, 16);
for (int x : a) in.range(x, 1, 100);
return s.minJump(a);
