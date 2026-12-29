class Solution {
public:
    bool isSelfCrossing(vector<int>& distance) { // @5
        int n = int(distance.size()); // @6
        for (int i = 3; i < n; ++i) { // @7
            long long a = distance[i - 0]; // @8
            long long b = distance[i - 1]; // @9
            long long c = distance[i - 2]; // @10
            long long d = distance[i - 3]; // @11
            if (a >= c && b <= d) { // @12
                return true; // @13
            }
            if (i >= 4) { // @15
                long long e = distance[i - 4]; // @16
                if (b == d && a + e >= c) { // @17
                    return true; // @18
                }
                if (i >= 5) { // @20
                    long long f = distance[i - 5]; // @21
                    if (c >= e && a + e >= c && b <= d && b + f >= d) { // @22
                        return true; // @23
                    }
                }
            }
        }
        return false; // @28
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=32,"数据尺寸无效。");
for(int x:a) in.range(x,1,2147483647);
return s.isSelfCrossing(a);
