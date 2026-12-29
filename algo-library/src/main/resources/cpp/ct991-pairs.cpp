class Solution {
public:
    int sumFourDivisors(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int ans = 0; // @7
        for (int x : nums) { // @8
            int count = 0; // @9
            int sum = 0; // @10
            int d = 1; // @11
            while (d * d <= x) { // @12
                if (x % d == 0) { // @13
                    int other = x / d; // @14
                    sum += d; // @15
                    count += 1; // @16
                    if (d != other) { // @17
                        sum += other; // @18
                        count += 1; // @19
                    }
                }
                d += 1; // @22
            }
            if (count == 4) { // @24
                ans += sum; // @25
            }
        }
        return ans; // @28
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数据尺寸无效。");
for(int x:a) in.range(x,1,100000);
return s.sumFourDivisors(a);
