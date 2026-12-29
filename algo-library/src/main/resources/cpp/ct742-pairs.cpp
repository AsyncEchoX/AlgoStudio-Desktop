class Solution {
public:
    int maxProduct(const vector<int>& a) { // @5
        int best = 0; // @6
        for (int i=0;i<int(a.size());i++) { // @7
            for (int j=i+1;j<int(a.size());j++) { // @8
                int value = (a[i]-1)*(a[j]-1); // @9
                best = max(best,value); // @10
            }
        }
        return best; // @13
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=40,"数量应为 2 至 40 项。");
for(int x:a) in.range(x,1,1000);
return s.maxProduct(a);
