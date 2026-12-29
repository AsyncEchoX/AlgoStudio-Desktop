class Solution {
public:
    int minMoves(const vector<int>& nums, int limit) { // @5
        int n = int(nums.size()); // @6
        int pairs = n / 2; // @7
        int best = n; // @8
        vector<int> delta(2 * limit + 2); // @9
        for (int i = 0; i < pairs; ++i) { // @10
            int x = nums[i]; // @11
            int y = nums[n - 1 - i]; // @12
            int lo = min(x, y) + 1; // @13
            int hi = max(x, y) + limit; // @14
            int sum = x + y; // @15
            --delta[lo]; // @16
            ++delta[hi + 1]; // @17
            --delta[sum]; // @18
            ++delta[sum + 1]; // @19
        }
        int cost = n; // @21
        for (int goal = 2; goal <= 2 * limit; ++goal) { // @22
            cost += delta[goal]; // @23
            best = min(best, cost); // @24
        }
        return best; // @26
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,64);
for(int z:a) in.range(z,1,64);
int b=in.range(in.num(),1,64);
in.check(a.size()%2==0,"要求偶数长度。"); for(int v:a)in.range(v,1,b);
return s.minMoves(a, b);
