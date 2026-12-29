class Solution {
public:
    int largestSumAfterKNegations(vector<int>& a,int k) { // @5
        int sum = 0; // @6
        sort(a.begin(),a.end()); // @7
        int low = abs(a[0]); // @8
        for (int x:a) { // @9
            low = min(low,abs(x)); // @10
            if (k>0 && x<0) { // @11
                x = -x; // @12
                k--; // @13
            }
            sum += x; // @15
        }
        if (k%2==1) { // @17
            sum -= 2*low; // @18
        }
        return sum; // @20
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数量应为 1 至 24 项。");
for(int x:a) in.range(x,-100,100);
return s.largestSumAfterKNegations(a,in.range(in.num(),1,30));
