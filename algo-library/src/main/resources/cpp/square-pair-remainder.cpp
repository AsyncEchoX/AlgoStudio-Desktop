class Solution {
public:
    bool judgeSquareSum(int c) { // @5
        int a = 0; // @6
        while (static_cast<long long>(a) * a <= c / 2) { // @7
            int remain = c - a * a; // @8
            int b = static_cast<int>(sqrt(remain)); // @9
            if (b * b == remain) { // @10
                return true; // @11
            }
            a += 1; // @13
        }
        return false; // @15
    }
};
%%
auto c = in.num();
in.check(0 <= c && c <= 2147483647, "c 取值为 0 至 2147483647。"s);
return s.judgeSquareSum(c);
