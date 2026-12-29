class Solution {
public:
    double cubeRoot(double x) { // @5
        double value = std::abs(x); // @6
        double low = 0.0; // @7
        double high = std::max(1.0, value); // @8
        for (int i = 0; i < 96; ++i) { // @9
            double mid = (low + high) / 2.0; // @10
            if (mid * mid * mid < value) { // @11
                low = mid; // @12
            } else { // @13
                high = mid; // @14
            }
            if (high - low < 1e-13) { // @16
                break; // @17
            }
        }
        double result = (low + high) / 2.0; // @20
        return x < 0.0 ? -result : result; // @21
    }
};
%%
istringstream numberInput(in.line());
double x;
in.check(bool(numberInput >> x) && (numberInput >> ws).eof() && isfinite(x), "需要有限实数");
in.check(-1000000000.0 <= x && x <= 1000000000.0, "输入应为绝对值不超过十亿的有限实数。"s);
double ansOut=s.cubeRoot(x);
ostringstream fmtOut;
fmtOut << fixed << setprecision(6) << (abs(ansOut)<=0.0000005 ? 0.0 : ansOut);
return fmtOut.str();
