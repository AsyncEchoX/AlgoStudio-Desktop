class Solution {
public:
    int hammingDistance(int x, int y) { // @5
        int total = 0; // @6
        int diff = x ^ y; // @7
        while (diff != 0) { // @8
            diff &= diff - 1; // @9
            ++total; // @10
        }
        return total; // @12
    }
};
%%
int a=in.range(in.num(),0,2147483647);
int b=in.range(in.num(),0,2147483647);
return s.hammingDistance(a, b);
