class Solution {
public:
    double champagneTower(int poured, int queryRow, int queryGlass) { // @5
        int r = queryRow; // @6
        int right = queryGlass; // @7
        int left = r - right; // @8
        vector<vector<double>> water(left + 1, vector<double>(right + 1)); // @9
        water[0][0] = poured; // @10
        for (int i = 0; i <= left; ++i) { // @11
            for (int j = 0; j <= right; ++j) { // @12
                if (i + j > 0) { // @13
                    double extra = 0.0; // @14
                    if (i > 0) { // @15
                        extra += max(0.0, water[i - 1][j] - 1.0); // @16
                    }
                    if (j > 0) { // @18
                        extra += max(0.0, water[i][j - 1] - 1.0); // @19
                    }
                    water[i][j] = extra / 2.0; // @21
                }
            }
        }
        return min(1.0, water[left][right]); // @25
    }
};
%%
int a=in.range(in.num(),0,1000000000);
int b=in.range(in.num(),0,99);
int c=in.range(in.num(),0,99);
in.check(c<=b,"列号超过该行范围。");
return s.champagneTower(a, b, c);
