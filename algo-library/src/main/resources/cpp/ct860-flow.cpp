class Solution {
public:
    int findMinMoves(vector<int>& machines) { // @5
        int n = int(machines.size()); // @6
        int total = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            total += machines[i]; // @9
        }
        if (total % n != 0) { // @11
            return -1; // @12
        }
        int avg = total / n; // @14
        int best = 0; // @15
        int flow = 0; // @16
        for (int i = 0; i < n; ++i) { // @17
            int extra = machines[i] - avg; // @18
            flow += extra; // @19
            best = max(best, abs(flow)); // @20
            best = max(best, extra); // @21
        }
        return best; // @23
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=32,"数据尺寸无效。");
for(int x:a) in.range(x,0,10000);
return s.findMinMoves(a);
