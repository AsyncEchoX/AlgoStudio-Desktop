class Solution {
public:
    int maxDistToClosest(vector<int>& seats) { // @5
        int n = int(seats.size()); // @6
        int best = 0; // @7
        vector<int> dist(n); // @8
        int gap = n; // @9
        for (int i = 0; i < n; ++i) { // @10
            gap = seats[i] == 1 ? 0 : gap + 1; // @11
            dist[i] = gap; // @12
        }
        gap = n; // @14
        for (int step = 0; step < n; ++step) { // @15
            int i = n - 1 - step; // @16
            gap = seats[i] == 1 ? 0 : gap + 1; // @17
            if (seats[i] == 0) { // @18
                int near = min(dist[i], gap); // @19
                best = max(best, near); // @20
            }
        }
        return best; // @23
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=64,"数据尺寸无效。");
for(int x:a) in.range(x,0,1);
int sum=accumulate(a.begin(),a.end(),0);in.check(sum>0&&sum<int(a.size()),"至少需要一个空位和一名乘客。");
return s.maxDistToClosest(a);
