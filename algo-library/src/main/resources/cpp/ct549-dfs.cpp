class Solution {
public:
    vector<int> numsSameConsecDiff(int n, int k) { // @5
        vector<int> out; // @6
        for (int i = 1; i <= 9; i++) { // @7
            visit(i, n - 1, k, out); // @8
        }
        return out; // @10
    }

    void visit(int x, int left, int k, vector<int>& out) { // @13
        if (left == 0) { // @14
            out.push_back(x); // @15
            return; // @16
        }
        for (int d = 0; d <= 9; d++) { // @18
            if (abs(x % 10 - d) == k) { // @19
                visit(x * 10 + d, left - 1, k, out); // @20
            }
        }
        return; // @23
    }
};
%%
int n = in.range(in.num(), 2, 4);
int k = in.range(in.num(), 0, 9);
return s.numsSameConsecDiff(n, k);
