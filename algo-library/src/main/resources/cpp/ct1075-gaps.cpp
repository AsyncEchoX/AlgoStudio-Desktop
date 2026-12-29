class Solution {
public:
    int maxDistToClosest(vector<int>& seats) { // @5
        int n = int(seats.size()); // @6
        int best = 0; // @7
        int last = -1; // @8
        for (int i = 0; i < n; ++i) { // @9
            if (seats[i] == 1) { // @10
                if (last < 0) { // @11
                    best = i; // @12
                }
                else { // @14
                    best = max(best, (i - last) / 2); // @15
                }
                last = i; // @17
            }
        }
        best = max(best, n - 1 - last); // @20
        return best; // @21
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=64,"数据尺寸无效。");
for(int x:a) in.range(x,0,1);
int sum=accumulate(a.begin(),a.end(),0);in.check(sum>0&&sum<int(a.size()),"至少需要一个空位和一名乘客。");
return s.maxDistToClosest(a);
