class Solution {
public:
    int twoSumLessThanK(vector<int>& a, int k) { // @5
        int best = -1; // @6
        sort(a.begin(), a.end()); // @7
        int i = 0, j = int(a.size()) - 1; // @8
        while (i < j) { // @9
            int sum = a[i] + a[j]; // @10
            if (sum < k) { // @11
                best = max(best, sum); // @12
                i++; // @13
            } else { // @14
                j--; // @15
            }
        }
        return best; // @18
    }
};
%%
auto a=in.ints();
in.check(a.size()<=40,"至多 40 项。");
for(int x:a) in.range(x,1,1000);
return s.twoSumLessThanK(a,in.range(in.num(),1,2000));
