class Solution {
public:
    int integerReplacement(int n) { // @5
        long long x = n; // @6
        int steps = 0; // @7
        while (x > 1) { // @8
            if (x % 2 == 0) { // @9
                x /= 2; // @10
            } else { // @11
                if (x == 3 || x % 4 == 1) { // @12
                    --x; // @13
                } else { // @14
                    ++x; // @15
                }
            }
            ++steps; // @18
        }
        return steps; // @20
    }
};
%%
int a=in.range(in.num(),1,2147483647);
return s.integerReplacement(a);
