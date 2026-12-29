class Solution {
public:
    vector<vector<int>> combinationSum3(int k, int n) { // @5
        vector<vector<int>> ans; // @6
        for (int mask = 511; mask >= 0; --mask) { // @7
            if (popcount((unsigned) mask) == k) { // @8
                int sum = 0; // @9
                vector<int> path; // @10
                for (int x = 1; x <= 9; ++x) { // @11
                    if ((mask & (1 << (9 - x))) != 0) { // @12
                        path.push_back(x); // @13
                        sum += x; // @14
                    }
                }
                if (sum == n) { // @17
                    ans.push_back(path); // @18
                }
            }
        }
        return ans; // @22
    }
};
%%
int a=in.range(in.num(),2,9);
int b=in.range(in.num(),1,60);
return s.combinationSum3(a, b);
