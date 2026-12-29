class Solution {
public:
    vector<int> distributeCandies(int candies,int people) { // @5
        vector<int> out(people); // @6
        int k = 1; // @7
        while (candies>0) { // @8
            int i = (k-1)%people; // @9
            int give = min(k,candies); // @10
            out[i] += give; // @11
            candies -= give; // @12
            k++; // @13
        }
        return out; // @15
    }
};
%%
int n=in.range(in.num(),1,500);
return s.distributeCandies(n,in.range(in.num(),1,20));
