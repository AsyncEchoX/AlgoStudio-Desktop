class Solution {
public:
    bool isPowerOfTwo(int n) { // @5
        if (n <= 0) { // @6
            return false; // @7
        }
        while (n % 2 == 0) { // @9
            n = n / 2; // @10
        }
        return n == 1; // @12
    }
};
%%
auto n = in.num();
in.check(-2147483648LL <= n && n <= 2147483647, "n 取值为 -2147483648 至 2147483647。"s);
return s.isPowerOfTwo(n);
