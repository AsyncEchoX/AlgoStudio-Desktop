class Solution {
public:
    int findMaxConsecutiveOnes(const vector<int>& a) { // @5
        int best = 0; // @6
        int prev = -1; // @7
        int n=int(a.size()); // @8
        for (int i=0;i<=n;i++) { // @9
            if (i==n || a[i]==0) { // @10
                int gap = i-prev-1; // @11
                best=max(best,gap); // @12
                prev = i; // @13
            }
        }
        return best; // @16
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=80,"数量应为 1 至 80 项。");
for(int x:a) in.range(x,0,1);
return s.findMaxConsecutiveOnes(a);
