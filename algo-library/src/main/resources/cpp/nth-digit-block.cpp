class Solution {
public:
    int findNthDigit(int n) { // @5
        long long offset = static_cast<long long>(n) - 1; // @6
        int width = 1; // @7
        long long start = 1LL; // @8
        while (offset >= 9 * start * width) { // @9
            offset -= 9 * start * width; // @10
            start *= 10; // @11
            width += 1; // @12
        }
        long long value = start + offset / width; // @14
        int shift = width - 1 - static_cast<int>(offset % width); // @15
        for (int i = 0; i < shift; ++i) { // @16
            value /= 10; // @17
        }
        return static_cast<int>(value % 10); // @19
    }
};
%%
auto n = in.num();
in.check(n > 0, "位置必须从 1 开始。"s);
return s.findNthDigit(n);
