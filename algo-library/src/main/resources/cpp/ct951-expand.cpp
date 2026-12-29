class Solution {
public:
    int countTriplets(const vector<int>& a) { // @5
        int n = a.size(); // @6
        int ans = 0; // @7
        for (int i=0;i+1<n;i++) { // @8
            int x = a[i]; // @9
            for (int k=i+1;k<n;k++) { // @10
                x ^= a[k]; // @11
                if (x==0) { // @12
                    ans += k-i; // @13
                }
            }
        }
        return ans; // @17
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数量应为 1 至 24 项。");
for(int x:a) in.range(x,1,100000000);
return s.countTriplets(a);
