class Solution {
public:
    int maxCoins(vector<int>& piles) { // @5
        int n = piles.size()/3; // @6
        int ans = 0; // @7
        sort(piles.begin(),piles.end()); // @8
        for (int i=n;i<3*n;i+=2) { // @9
            ans += piles[i]; // @10
        }
        return ans; // @12
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=3 && int(a.size())<=30,"数量应为 3 至 30 项。");
for(int x:a) in.range(x,1,10000);
in.check(a.size()%3==0,"长度须为三的倍数。"); return s.maxCoins(a);
