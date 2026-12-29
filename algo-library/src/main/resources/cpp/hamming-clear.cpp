class Solution {
public:
    int hammingWeight(long long n) { // @5
        int count = 0; // @6
        while (n != 0) { // @7
            n = n & n - 1; // @8
            count += 1; // @9
        }
        return count; // @11
    }
};
%%
istringstream numberInput(in.line());
long long n;
in.check(bool(numberInput >> n) && (numberInput >> ws).eof(), "需要 64 位整数");
in.check(0 <= n && n <= 4294967295LL, "n 取值为 0 至 4294967295。"s);
return s.hammingWeight(n);
