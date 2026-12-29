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
        while (depth>0) { // @13
            path.push_back(label); // @14
            int mirror=3*base-1-label; // @15
            label=mirror/2; // @16
            base/=2; // @17
            depth--; // @18
        }
        reverse(path.begin(),path.end()); // @20
        return path; // @21
    }
};
%%
return s.pathInZigZagTree(in.range(in.num(),1,1000000000));
