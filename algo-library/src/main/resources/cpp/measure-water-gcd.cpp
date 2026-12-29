class Solution {
public:
    bool canMeasureWater(int a, int b, int target) { // @5
        if (target > a + b) { // @6
            return false; // @7
        }
        while (b != 0) { // @9
            int remain = a % b; // @10
            a = b; // @11
            b = remain; // @12
        }
        return target % a == 0; // @14
    }
};
%%
auto a = in.num();
auto b = in.num();
auto target = in.num();
in.check(1 <= a && a <= 24, "a 取值为 1 至 24。"s);
in.check(1 <= b && b <= 24, "b 取值为 1 至 24。"s);
in.check(0 <= target && target <= 100, "target 取值为 0 至 100。"s);
return s.canMeasureWater(a, b, target);
