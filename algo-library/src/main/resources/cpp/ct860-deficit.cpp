class Solution {
public:
    int findMinMoves(vector<int>& machines) { // @5
        int n = int(machines.size()); // @6
        vector<int> suffix(n + 1); // @7
        for (int j = 0; j < n; ++j) { // @8
            int i = n - 1 - j; // @9
            suffix[i] = machines[i] + suffix[i + 1]; // @10
        }
        int total = suffix[0]; // @12
        if (total % n != 0) { // @13
            return -1; // @14
        }
        int avg = total / n; // @16
        int best = 0; // @17
        int left = 0; // @18
        for (int i = 0; i < n; ++i) { // @19
            int needL = i * avg - left; // @20
            int needR = (n - i - 1) * avg - suffix[i + 1]; // @21
            int send = max(needL, 0) + max(needR, 0); // @22
            best = max(best, send); // @23
            left += machines[i]; // @24
        }
        return best; // @26
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=32,"数据尺寸无效。");
for(int x:a) in.range(x,0,10000);
return s.findMinMoves(a);
