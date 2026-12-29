class Solution {
public:
    int maxProfit(const vector<int>& inventory, int orders) { // @5
        int n = int(inventory.size()); // @6
        long long total = 0; // @7
        long long remaining = orders; // @8
        long long lo = 1; // @9
        long long hi = 1000000000; // @10
        while (lo < hi) { // @11
            long long mid = (lo + hi) / 2; // @12
            long long above = 0; // @13
            for (int v : inventory) { // @14
                above += max(0LL, v - mid); // @15
            }
            if (above < orders) { // @17
                hi = mid; // @18
            } else { // @19
                lo = mid + 1; // @20
            }
        }
        for (int i = 0; i < n; ++i) { // @23
            long long count = max(0LL, inventory[i] - lo); // @24
            total += (inventory[i] + lo + 1) * count / 2; // @25
            remaining -= count; // @26
        }
        total += remaining * lo; // @28
        return int(total % 1000000007); // @29
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000000000);
int b=in.range(in.num(),1,1000000000);
in.check(accumulate(a.begin(),a.end(),0LL)>=b,"订单不能超出库存。");
return s.maxProfit(a, b);
