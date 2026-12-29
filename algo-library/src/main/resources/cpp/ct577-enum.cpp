class Solution {
public:
    int twoSumLessThanK(vector<int>& a, int k) { // @5
        int best = -1; // @6
        int n = int(a.size()); // @7
        for (int i = 0; i < n; i++) { // @8
            for (int j = i + 1; j < n; j++) { // @9
                int sum = a[i] + a[j]; // @10
                if (sum < k && sum > best) { // @11
                    best = sum; // @12
                }
            }
        }
        return best; // @16
    }
};
%%
auto a=in.ints();
in.check(a.size()<=40,"至多 40 项。");
for(int x:a) in.range(x,1,1000);
return s.twoSumLessThanK(a,in.range(in.num(),1,2000));
