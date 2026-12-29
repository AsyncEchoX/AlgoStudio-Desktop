class Solution {
public:
    int numberOfPatterns(int m, int n) { // @5
        int total = 0; // @6
        vector<int> counts(10); // @7
        vector<int> roots = {0,1,4}; // @8
        vector<int> weight = {4,4,1}; // @9
        vector<int> path(9); // @10
        vector<int> used(9); // @11
        vector<int> cursor(9); // @12
        for (int i = 0; i < 3; ++i) { // @13
            int d = 0; // @14
            path[0] = roots[i]; // @15
            used[path[0]] = 1; // @16
            cursor[0] = 0; // @17
            counts[1] += weight[i]; // @18
            while (d >= 0) { // @19
                int u = path[d]; // @20
                if (d + 1 == n || cursor[d] == 9) { // @21
                    used[u] = 0; // @22
                    d -= 1; // @23
                }
                else { // @25
                    int v = cursor[d]; // @26
                    cursor[d] += 1; // @27
                    if (used[v] == 0) { // @28
                        int row = u / 3 + v / 3; // @29
                        int col = u % 3 + v % 3; // @30
                        int mid = (row / 2) * 3 + col / 2; // @31
                        if (row % 2 != 0 || col % 2 != 0 || used[mid] == 1) { // @32
                            d += 1; // @33
                            path[d] = v; // @34
                            used[v] = 1; // @35
                            cursor[d] = 0; // @36
                            counts[d + 1] += weight[i]; // @37
                        }
                    }
                }
            }
        }
        for (int length = m; length < n + 1; ++length) { // @43
            total += counts[length]; // @44
        }
        return total; // @46
    }
};
%%
int m=in.range(in.num(),1,9);
int n=in.range(in.num(),1,9);
in.check(m <= n,"长度区间无效。");
return s.numberOfPatterns(m,n);
