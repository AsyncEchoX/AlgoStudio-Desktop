class Solution {
public:
    vector<int>& swapNumbers(vector<int>& a) { // @5
        if ((a[0] < 0) == (a[1] < 0)) { // @6
            a[0] -= a[1]; // @7
            a[1] += a[0]; // @8
            a[0] = a[1]-a[0]; // @9
        } else { // @10
            a[0] += a[1]; // @11
            a[1] = a[0]-a[1]; // @12
            a[0] -= a[1]; // @13
        }
        return a; // @15
    }
};
%%
auto a=in.ints();
in.check(a.size()==2,"需要两个整数。");
return s.swapNumbers(a);
