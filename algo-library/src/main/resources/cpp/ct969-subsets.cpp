class Solution {
public:
    int findMaximizedCapital(int k, int w, vector<int>& profits, vector<int>& capital) { // @5
        int n = int(profits.size()); // @6
        int size = 1 << n; // @7
        vector<int> money(size); // @8
        fill(money.begin(), money.end(), -1); // @9
        money[0] = w; // @10
        int best = w; // @11
        for (int mask = 0; mask < size; ++mask) { // @12
            if (money[mask] >= 0) { // @13
                best = max(best, money[mask]); // @14
                int used = __builtin_popcount(mask); // @15
                if (used < k) { // @16
                    for (int i = 0; i < n; ++i) { // @17
                        if ((mask & (1 << i)) == 0 && capital[i] <= money[mask]) { // @18
                            int next = mask | (1 << i); // @19
                            money[next] = money[mask] + profits[i]; // @20
                        }
                    }
                }
            }
        }
        return best; // @26
    }
};
%%
int k=in.range(in.num(),0,100);
int w=in.range(in.num(),0,1000000000);
auto p=in.ints();
in.check(int(p.size())>=1 && int(p.size())<=9,"数据尺寸无效。");
for(int x:p) in.range(x,0,10000);
auto c=in.ints();
in.check(int(c.size())>=1 && int(c.size())<=9,"数据尺寸无效。");
for(int x:c) in.range(x,0,1000000000);
in.check(int(p.size()) == int(c.size()),"项目门槛与利润数量必须相同。");
return s.findMaximizedCapital(k,w,p,c);
