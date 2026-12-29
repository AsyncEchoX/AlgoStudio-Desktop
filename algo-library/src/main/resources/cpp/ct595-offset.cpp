class Solution {
public:
    int findNthDigit(int n) { // @5
        long long offset = n; // @6
        if (n < 10) { // @7
            return n; // @8
        }
        offset -= 10; // @10
        long long start = 10; // @11
        int width = 2; // @12
        while (offset >= 9 * start * width) { // @13
            offset -= 9 * start * width; // @14
            start *= 10; // @15
            ++width; // @16
        }
        long long value = start + offset / width; // @18
        int pos = int(offset % width); // @19
        return to_string(value)[pos] - '0'; // @20
    }
};
%%
return s.findNthDigit(in.range(in.num(),0,2147483647));
