class Solution {
public:
    int minSubArrayLen(int target, vector<int>& a) { // @5
        int best = int(a.size()) + 1; // @6
        for (int l = 0; l < int(a.size()); l++) { // @7
            long long sum = 0; // @8
            for (int r = l; r < int(a.size()); r++) { // @9
                sum += a[r]; // @10
                if (sum >= target) { // @11
                    best = min(best, r - l + 1); // @12
                    break; // @13
                }
            }
        }
        return best > int(a.size()) ? 0 : best; // @17
    }
};
%%
auto a = in.ints();
for (int x : a) in.check(x > 0, "此窗口算法需要所有元素都是正数");
int target = in.range(in.num(), 1, INT_MAX);
return s.minSubArrayLen(target, a);
