class Solution {
public:
    bool isPerfectSquare(int x) { // @5
        long long root = x; // @6
        while (root > x / root) { // @7
            root = (root + x / root) / 2; // @8
        }
        return root * root == x; // @10
    }
};
%%
int x=in.range(in.num(),1,2147483647);
return s.isPerfectSquare(x);
