class Solution {
public:
    bool canPlaceFlowers(vector<int>& bed, int target) { // @5
        int n = int(bed.size()); // @6
        int added = 0; // @7
        int last = -1; // @8
        for (int i = 0; i < n + 1; ++i) { // @9
            if (i == n || bed[i] == 1) { // @10
                int free = i - last - 1; // @11
                if (last >= 0) { // @12
                    free -= 1; // @13
                }
                if (i < n) { // @15
                    free -= 1; // @16
                }
                free = max(0, free); // @18
                added += (free + 1) / 2; // @19
                last = i; // @20
            }
        }
        return added >= target; // @23
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=48,"数据尺寸无效。");
for(int x:a) in.range(x,0,1);
int n=in.range(in.num(),0,48);
in.check(n <= int(a.size()),"新增数量超出花坛长度。");
for(int i=1;i<int(a.size());i++)in.check(a[i]+a[i-1]<=1,"原花坛存在相邻花。");
return s.canPlaceFlowers(a,n);
