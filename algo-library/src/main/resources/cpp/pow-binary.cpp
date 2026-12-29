class Solution {
public:
    double myPow(double x, int n) { // @5
        long long power = static_cast<long long>(n); // @6
        if (power < 0) { // @7
            x = 1.0 / x; // @8
            power = -power; // @9
        }
        double ans = 1.0; // @11
        while (power > 0) { // @12
            if ((power & 1) == 1) { // @13
                ans *= x; // @14
            }
            power /= 2; // @16
            if (power > 0) { // @17
                x *= x; // @18
            }
        }
        return ans; // @21
    }
};
%%
istringstream numberInput(in.line());
double x;
in.check(bool(numberInput >> x) && (numberInput >> ws).eof() && isfinite(x), "需要有限实数");
auto n = in.num();
in.check((-100.0 <= x && x <= 100.0) && (x != 0.0 || n > 0), "底数范围为 −100 至 100，零底数要求正指数。"s);
in.check(std::abs(x) == 1.0 || x == 0.0 || std::abs(x) >= 0.01 && (-100 <= n && n <= 100), "普通底数的绝对值至少 0.01，指数在 −100 到 100 之间。"s);
return s.myPow(x, n);
