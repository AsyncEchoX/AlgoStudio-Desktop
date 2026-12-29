class Solution {
public:
    int monotoneIncreasingDigits(int n) { // @5
        int unit = 1; // @6
        while (n > 0 && unit <= (n - 1) / 10) { // @7
            unit = unit * 10 + 1; // @8
        }
        int result = 0; // @10
        for (int layer = 0; layer < 9; ++layer) { // @11
            while (unit > n - result) { // @12
                unit = unit / 10; // @13
            }
            result += unit; // @15
        }
        return result; // @17
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 1000000000, "n 取值为 0 至 1000000000。"s);
return s.monotoneIncreasingDigits(n);
