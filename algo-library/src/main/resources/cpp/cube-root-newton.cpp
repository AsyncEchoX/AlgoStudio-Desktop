class Solution {
public:
    double cubeRoot(double x) { // @5
        if (x == 0.0) { // @6
            return 0.0; // @7
        }
        double value = std::abs(x); // @9
        double guess = std::max(1.0, value); // @10
        for (int i = 0; i < 150; ++i) { // @11
            double nextValue = (2.0 * guess + value / (guess * guess)) / 3.0; // @12
            if (std::abs(guess - nextValue) < 1e-13) { // @13
                guess = nextValue; // @14
                break; // @15
            }
            guess = nextValue; // @17
        }
        return x < 0.0 ? -guess : guess; // @19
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
