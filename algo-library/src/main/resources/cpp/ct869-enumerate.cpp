class Solution {
public:
    int numIdenticalPairs(const vector<int>& a) { // @5
        int ans = 0; // @6
        int n = a.size(); // @7
        for (int i=0;i<n;i++) { // @8
            for (int j=i+1;j<n;j++) { // @9
                if (a[i]==a[j]) { // @10
                    ans++; // @11
                }
            }
        }
        return ans; // @15
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数量应为 1 至 24 项。");
for(int x:a) in.range(x,1,100);
return s.numIdenticalPairs(a);
