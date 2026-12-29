class Solution {
public:
    vector<int> numsSameConsecDiff(int n, int k) { // @5
        vector<int> level; // @6
        for (int i = 1; i <= 9; i++) { // @7
            level.push_back(i); // @8
        }
        for (int len = 1; len < n; len++) { // @10
            vector<int> next; // @11
            for (int x : level) { // @12
                int d = x % 10; // @13
                if (d >= k) { // @14
                    next.push_back(x * 10 + d - k); // @15
                }
                if (k > 0 && d + k < 10) { // @17
                    next.push_back(x * 10 + d + k); // @18
                }
            }
            level = move(next); // @21
        }
        return level; // @23
    }
};
%%
int n = in.range(in.num(), 2, 4);
int k = in.range(in.num(), 0, 9);
return s.numsSameConsecDiff(n, k);
