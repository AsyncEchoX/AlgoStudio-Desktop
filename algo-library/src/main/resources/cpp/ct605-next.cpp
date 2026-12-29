class Solution {
public:
    vector<vector<int>> combinationSum3(int k, int n) { // @5
        vector<vector<int>> ans; // @6
        vector<int> path; // @7
        for (int i = 1; i <= k; ++i) { // @8
            path.push_back(i); // @9
        }
        bool more = true; // @11
        while (more) { // @12
            int sum = 0; // @13
            for (int x : path) { // @14
                sum += x; // @15
            }
            if (sum == n) { // @17
                ans.push_back(path); // @18
            }
            int pos = k - 1; // @20
            while (pos >= 0 && path[pos] == 10 - k + pos) { // @21
                --pos; // @22
            }
            more = pos >= 0; // @24
            if (more) { // @25
                ++path[pos]; // @26
                for (int i = pos + 1; i < k; ++i) { // @27
                    path[i] = path[i - 1] + 1; // @28
                }
            }
        }
        return ans; // @32
    }
};
%%
int a=in.range(in.num(),2,9);
int b=in.range(in.num(),1,60);
return s.combinationSum3(a, b);
