class Solution {
public:
    int sumNums(int n) { // @5
        vector<int> total(1); // @6
        visit(n,total); // @7
        return total[0]; // @8
    }
    bool visit(int k,vector<int>& total) { // @10
        int next = k-1; // @11
        total[0] += k; // @12
        bool done = next==0 || visit(next,total); // @13
        return done; // @14
    }
};
%%
return s.sumNums(in.range(in.num(),1,100));
