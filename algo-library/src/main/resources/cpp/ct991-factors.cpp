class Solution {
public:
    int sumFourDivisors(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int ans = 0; // @7
        for (int x : nums) { // @8
            int p = 2; // @9
            while (p * p <= x && x % p != 0) { // @10
                p += 1; // @11
            }
            if (p * p <= x) { // @13
                int q = x / p; // @14
                if (q == p * p) { // @15
                    ans += 1 + p + q + x; // @16
                }
                else { // @18
                    bool prime = q != p; // @19
                    int d = 2; // @20
                    while (d * d <= q && prime) { // @21
                        if (q % d == 0) { // @22
                            prime = false; // @23
                        }
                        d += 1; // @25
                    }
                    if (prime) { // @27
                        ans += (1 + p) * (1 + q); // @28
                    }
                }
            }
        }
        return ans; // @33
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数据尺寸无效。");
for(int x:a) in.range(x,1,100000);
return s.sumFourDivisors(a);
