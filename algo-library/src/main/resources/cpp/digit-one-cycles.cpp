class Solution {
public:
    int countDigitOne(int n) { // @5
        long long place = 1LL; // @6
        long long total = 0LL; // @7
        while (place <= n) { // @8
            long long high = n / place / 10; // @9
            long long current = n / place % 10; // @10
            long long low = n % place; // @11
            total += high * place; // @12
            if (current == 1) { // @13
                total += low + 1; // @14
            }
            if (current > 1) { // @16
                total += place; // @17
            }
            place *= 10; // @19
        }
        return static_cast<int>(total); // @21
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 1000000000, "n 取值为 0 至 1000000000。"s);
return s.countDigitOne(n);
