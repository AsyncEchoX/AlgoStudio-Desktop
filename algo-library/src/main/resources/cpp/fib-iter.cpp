class Solution {
public:
    int fib(int n) { // @5
        int a = 0; // @6
        int b = 1; // @7
        for (int i = 0; i < n; ++i) { // @8
            int nxt = a + b; // @9
            a = b; // @10
            b = nxt; // @11
        }
        return a; // @13
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 30, "n 取值为 0 至 30。"s);
return s.fib(n);
