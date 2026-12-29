class Solution {
public:
    int translateNum(int num) { // @5
        int prev = 1; // @6
        int current = 1; // @7
        while (num >= 10) { // @8
            int pair = num % 100; // @9
            int ways = current; // @10
            if (10 <= pair && pair <= 25) { // @11
                ways += prev; // @12
            }
            prev = current; // @14
            current = ways; // @15
            num = num / 10; // @16
        }
        return current; // @18
    }
};
%%
auto num = in.num();
in.check(0 <= num && num <= 2147483647, "num 取值为 0 至 2147483647。"s);
return s.translateNum(num);
