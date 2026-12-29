class Solution {
public:
    int minMoves(const vector<int>& nums, int limit) { // @5
        int n = int(nums.size()); // @6
        int pairs = n / 2; // @7
        int best = n; // @8
        for (int goal = 2; goal <= 2 * limit; ++goal) { // @9
            int cost = 0; // @10
            for (int i = 0; i < pairs; ++i) { // @11
                int x = nums[i]; // @12
                int y = nums[n - 1 - i]; // @13
                if (x + y != goal) { // @14
                    bool keepX = goal - x >= 1 && goal - x <= limit; // @15
                    bool keepY = goal - y >= 1 && goal - y <= limit; // @16
                    if (keepX || keepY) { // @17
                        ++cost; // @18
                    } else { // @19
                        cost += 2; // @20
                    }
                }
            }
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
