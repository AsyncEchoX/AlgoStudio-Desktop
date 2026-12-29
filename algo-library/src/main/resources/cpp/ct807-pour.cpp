class Solution {
public:
    double champagneTower(int poured, int queryRow, int queryGlass) { // @5
        int r = queryRow; // @6
        vector<double> flow(r + 1); // @7
        flow[0] = poured; // @8
        for (int i = 0; i < r; ++i) { // @9
            for (int j = i; j >= 0; --j) { // @10
                double half = max(0.0, flow[j] - 1.0) / 2.0; // @11
                flow[j] = half; // @12
                flow[j + 1] += half; // @13
            }
        }
        return min(1.0, flow[queryGlass]); // @16
    }
};
%%
int a=in.range(in.num(),0,1000000000);
int b=in.range(in.num(),0,99);
int c=in.range(in.num(),0,99);
in.check(c<=b,"列号超过该行范围。");
return s.champagneTower(a, b, c);
