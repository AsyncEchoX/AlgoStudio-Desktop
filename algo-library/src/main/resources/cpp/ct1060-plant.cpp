class Solution {
public:
    bool canPlaceFlowers(vector<int>& bed, int target) { // @5
        int n = int(bed.size()); // @6
        int added = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            bool left = i == 0 || bed[i - 1] == 0; // @9
            bool right = i == n - 1 || bed[i + 1] == 0; // @10
            if (bed[i] == 0 && left && right) { // @11
                bed[i] = 1; // @12
                added += 1; // @13
            }
        }
        return added >= target; // @16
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
