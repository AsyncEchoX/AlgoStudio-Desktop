class Solution {
public:
    int hIndex(const vector<int>& a) { // @5
        int n = int(a.size()); // @6
        int l = 0, r = n; // @7
        while (l < r) { // @8
            int m = (l+r)/2; // @9
            if (a[m] >= n-m) { // @10
                r = m; // @11
            } else { // @12
                l = m+1; // @13
            }
        }
        return n-l; // @16
    }
};
%%
auto a=in.ints();
in.check(a.size()>=1 && a.size()<=60,"需要 1 至 60 项。");
int prev=0;
for(int x:a){ in.check(x>=prev && x<=1000,"引用数须在 0 至 1000 之间且非递减。");
prev=x;
} return s.hIndex(a);
