class Solution {
public:
    int lastRemaining(int n) { // @5
        int count = n; // @6
        int head = 1; // @7
        int step = 1; // @8
        bool left = true; // @9
        while (count > 1) { // @10
            if (left || count % 2 == 1) { // @11
                head += step; // @12
            }
            count /= 2; // @14
            step *= 2; // @15
            left = !left; // @16
        }
        return head; // @18
    }
};
%%
int a=in.range(in.num(),1,1000000000);
return s.lastRemaining(a);
