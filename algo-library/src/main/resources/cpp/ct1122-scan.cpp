class Solution {
public:
    vector<int> finalPrices(const vector<int>& prices) { // @5
        vector<int> out=prices; // @6
        int n=prices.size(); // @7
        for (int i=0;i<n;i++) { // @8
            for (int j=i+1;j<n;j++) { // @9
                if (prices[j]<=prices[i]) { // @10
                    out[i]-=prices[j]; // @11
                    break; // @12
                }
            }
        }
        return out; // @16
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,1,1000);
return s.finalPrices(a);
