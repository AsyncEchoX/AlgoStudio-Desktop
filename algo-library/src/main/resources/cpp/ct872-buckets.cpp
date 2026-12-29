class Solution {
public:
    int maxCoins(vector<int>& piles) { // @5
        int n = piles.size()/3; // @6
        int ans = 0; // @7
        map<int,int,greater<int>> freq; // @8
        for (int v:piles) { // @9
            freq[v]++; // @10
        }
        int seen = 0; // @12
        for (auto& item:freq) { // @13
            int v = item.first; // 取得本组硬币数。
            int take = min(freq.at(v),2*n-seen); // @14
            int mine = (seen+take)/2-seen/2; // @15
            ans += mine*v; // @16
            seen += take; // @17
        }
        return ans; // @19
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=3 && int(a.size())<=30,"数量应为 3 至 30 项。");
for(int x:a) in.range(x,1,10000);
in.check(a.size()%3==0,"长度须为三的倍数。"); return s.maxCoins(a);
