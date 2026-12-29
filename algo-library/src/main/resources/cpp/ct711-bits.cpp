class Solution {
public:
    int hIndex(const vector<int>& a) { // @5
        int n = int(a.size()); // @6
        int step = 1; // @7
        while (step <= n/2) { // @8
            step *= 2; // @9
        }
        int h = 0; // @11
        while (step > 0) { // @12
            int candidate = h+step; // @13
            if (candidate <= n && a[n-candidate] >= candidate) { // @14
                h = candidate; // @15
            }
            step /= 2; // @17
        }
        return h; // @19
    }
};
%%
auto a=in.ints();
in.check(a.size()>=1 && a.size()<=60,"需要 1 至 60 项。");
int prev=0;
for(int x:a){ in.check(x>=prev && x<=1000,"引用数须在 0 至 1000 之间且非递减。");
prev=x;
} return s.hIndex(a);
