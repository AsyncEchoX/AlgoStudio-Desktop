class Solution {
public:
    int clumsy(int n) { // @5
        int term = n; // @6
        int total = 0; // @7
        for (int x=n-1;x>=1;x--) { // @8
            int op = (n-1-x)%4; // @9
            if (op==0) { // @10
                term *= x; // @11
            } else if (op==1) { // @12
                term /= x; // @13
            } else { // @14
                total += term; // @15
                term = op==2 ? x : -x; // @16
            }
        }
        return total+term; // @19
    }
};
%%
return s.clumsy(in.range(in.num(),1,100));
