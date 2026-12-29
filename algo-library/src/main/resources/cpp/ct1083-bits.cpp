class Solution {
public:
    vector<int> pathInZigZagTree(int label) { // @5
        vector<int> path; // @6
        int base=1; // @7
        int depth=1; // @8
        while (base<=label/2) { // @9
            base*=2; // @10
            depth++; // @11
        }
        int normal=depth%2==0 ? 3*base-1-label : label; // @13
        for (int level=1;level<=depth;level++) { // @14
            int code=normal>>(depth-level); // @15
            int start=1<<(level-1); // @16
            int real=level%2==0 ? 3*start-1-code : code; // @17
            path.push_back(real); // @18
        }
        return path; // @20
    }
};
%%
return s.pathInZigZagTree(in.range(in.num(),1,1000000000));
