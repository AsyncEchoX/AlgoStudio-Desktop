class Solution {
public:
    bool judgeSquareSum(int c) { // @5
        int left = 0; // @6
        int right = static_cast<int>(sqrt(c)); // @7
        while (left <= right) { // @8
            long long total = static_cast<long long>(left) * left + static_cast<long long>(right) * right; // @9
            if (total == c) { // @10
                return true; // @11
            }
            if (total < c) { // @13
                left += 1; // @14
            } else { // @15
                right -= 1; // @16
            }
        }
        return false; // @19
    }
};
%%
auto c = in.num();
in.check(0 <= c && c <= 2147483647, "c 取值为 0 至 2147483647。"s);
return s.judgeSquareSum(c);
