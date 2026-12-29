class Solution {
public:
    int sumNums(int n) { // @5
        vector<int> total(1); // @6
        visit(n,n+1,total); // @7
        return total[0] >> 1; // @8
    }
    bool visit(int x,int y,vector<int>& total) { // @10
        int mask = -(y & 1); // @11
        int term = x & mask; // @12
        total[0] += term; // @13
        bool done = y==1 || visit(x<<1,y>>1,total); // @14
        return done; // @15
    }
};
%%
return s.sumNums(in.range(in.num(),1,100));
