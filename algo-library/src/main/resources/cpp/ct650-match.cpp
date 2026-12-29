class Solution {
public:
    bool canArrange(const vector<int>& a, int k) { // @5
        vector<int> count(k); // @6
        for (int x : a) { // @7
            int r = (x%k+k)%k; // @8
            int other = (k-r)%k; // @9
            if (count[other] > 0) { // @10
                count[other]--; // @11
            } else { // @12
                count[r]++; // @13
            }
        }
        int pending = 0; // @16
        for (int size : count) { // @17
            pending += size; // @18
        }
        return pending == 0; // @20
    }
};
%%
auto a=in.ints();
int k=in.range(in.num(),1,100);
in.check(a.size()>=2 && a.size()<=60 && a.size()%2==0,"需要 2 至 60 个整数且长度为偶数。");
for(int x:a) in.range(x,-100000,100000);
return s.canArrange(a,k);
