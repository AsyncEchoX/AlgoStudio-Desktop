class Solution {
public:
    int maxProfit(const vector<int>& inventory, int orders) { // @5
        int n = int(inventory.size()); // @6
        long long total = 0; // @7
        long long remaining = orders; // @8
        vector<int> a = inventory; // @9
        sort(a.begin(), a.end()); // @10
        for (int i = n - 1; i >= 0; --i) { // @11
            long long top = a[i]; // @12
            long long lower = i > 0 ? a[i - 1] : 0; // @13
            long long count = n - i; // @14
            long long take = min(remaining, (top - lower) * count); // @15
            long long rows = take / count; // @16
            long long low = top - rows; // @17
            total += (top + low + 1) * rows / 2 * count; // @18
            total += take % count * low; // @19
            remaining -= take; // @20
            if (remaining == 0) { // @21
                break; // @22
            }
        }
        return int(total % 1000000007); // @25
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000000000);
int b=in.range(in.num(),1,1000000000);
in.check(accumulate(a.begin(),a.end(),0LL)>=b,"订单不能超出库存。");
return s.maxProfit(a, b);
