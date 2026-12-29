class Solution {
public:
    int hammingDistance(int x, int y) { // @5
        int total = 0; // @6
        while (x != 0 || y != 0) { // @7
            if (x % 2 != y % 2) { // @8
                ++total; // @9
            }
            x >>= 1; // @11
            y >>= 1; // @12
        }
        return total; // @14
    }
};
%%
int a=in.range(in.num(),0,2147483647);
int b=in.range(in.num(),0,2147483647);
return s.hammingDistance(a, b);
