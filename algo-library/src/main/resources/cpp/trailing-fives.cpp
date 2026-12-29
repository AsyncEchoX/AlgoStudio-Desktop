class Solution {
public:
    int trailingZeroes(int n) { // @5
        int answer = 0; // @6
        while (n >= 5) { // @7
            n = n / 5; // @8
            answer += n; // @9
        }
        return answer; // @11
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 1000000000, "n 取值为 0 至 1000000000。"s);
return s.trailingZeroes(n);
