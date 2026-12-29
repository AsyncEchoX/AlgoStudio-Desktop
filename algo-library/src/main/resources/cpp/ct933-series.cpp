class Solution {
public:
    vector<int> distributeCandies(int candies,int people) { // @5
        vector<int> out(people); // @6
        int lo = 0, hi = candies; // @7
        while (lo<hi) { // @8
            int m = lo+(hi-lo+1)/2; // @9
            long long cost = 1LL*m*(m+1)/2; // @10
            if (cost<=candies) { // @11
                lo = m; // @12
            } else { // @13
                hi = m-1; // @14
            }
        }
        for (int i=0;i<people;i++) { // @17
            int count = (lo+people-1-i)/people; // @18
            out[i] = count*(2*i+2+(count-1)*people)/2; // @19
        }
        int rest = candies-lo*(lo+1)/2; // @21
        out[lo%people] += rest; // @22
        return out; // @23
    }
};
%%
int n=in.range(in.num(),1,500);
return s.distributeCandies(n,in.range(in.num(),1,20));
