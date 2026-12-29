class Solution {
public:
    int countDigitOne(int n) { // @5
        string text = to_string(n); // @6
        long long smaller = 0LL; // @7
        long long ones = 0LL; // @8
        long long exact = 0LL; // @9
        for (char ch : text) { // @10
            int d = (ch - '0'); // @11
            ones = ones * 10 + smaller + exact * d; // @12
            if (d > 1) { // @13
                ones += 1; // @14
            }
            smaller = smaller * 10 + d; // @16
            if (d == 1) { // @17
                exact += 1; // @18
            }
        }
        return static_cast<int>(ones + exact); // @21
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 1000000000, "n 取值为 0 至 1000000000。"s);
return s.countDigitOne(n);
