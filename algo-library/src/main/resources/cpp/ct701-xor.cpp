class Solution {
public:
    vector<int>& swapNumbers(vector<int>& a) { // @5
        a[0] ^= a[1]; // @6
        a[1] ^= a[0]; // @7
        a[0] ^= a[1]; // @8
        return a; // @9
    }
};
%%
auto a=in.ints();
in.check(a.size()==2,"需要两个整数。");
return s.swapNumbers(a);
