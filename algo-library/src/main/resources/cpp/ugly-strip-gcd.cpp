class Solution {
public:
    bool isUgly(int n) { // @5
        if (n <= 0) { // @6
            return false; // @7
        }
        while (n > 1) { // @9
            int a = n; // @10
            int b = 30; // @11
            while (b > 0) { // @12
                int remainder = a % b; // @13
                a = b; // @14
                b = remainder; // @15
            }
            if (a == 1) { // @17
                return false; // @18
            }
            n = n / a; // @20
        }
        return true; // @22
    }
};
%%
auto n = in.num();
in.check(-2147483648LL <= n && n <= 2147483647, "n 取值为 -2147483648 至 2147483647。"s);
return s.isUgly(n);
