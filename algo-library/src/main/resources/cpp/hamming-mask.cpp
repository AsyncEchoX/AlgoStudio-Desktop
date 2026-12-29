class Solution {
public:
    int hammingWeight(long long n) { // @5
        int count = 0; // @6
        for (int i = 0; i < 32; ++i) { // @7
            long long mask = static_cast<long long>(1) << i; // @8
            if ((n & mask) != 0) { // @9
                count += 1; // @10
            }
        }
        return count; // @13
    }
};
%%
istringstream numberInput(in.line());
long long n;
in.check(bool(numberInput >> n) && (numberInput >> ws).eof(), "需要 64 位整数");
in.check(0 <= n && n <= 4294967295LL, "n 取值为 0 至 4294967295。"s);
return s.hammingWeight(n);
