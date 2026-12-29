class Solution {
public:
    int minMoves(vector<int>& a) { // @5
        long long total = 0; // @6
        sort(a.begin(),a.end()); // @7
        int n = a.size(); // @8
        for (int i=n-1;i>0;i--) { // @9
            long long gap = 1LL*a[i]-a[i-1]; // @10
            total += gap*(n-i); // @11
        }
        return int(total); // @13
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,-1000000,1000000);
return s.minMoves(a);
