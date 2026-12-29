class Solution {
public:
    bool canArrange(const vector<int>& a, int k) { // @5
        vector<int> count(k); // @6
        for (int x : a) { // @7
            int r = (x%k+k)%k; // @8
            count[r]++; // @9
        }
        for (int r = 0; r < k; r++) { // @11
            int other = (k-r)%k; // @12
            if (other == r) { // @13
                if (count[r]%2 != 0) { // @14
                    return false; // @15
                }
            } else if (count[r] != count[other]) { // @17
                return false; // @18
            }
        }
        return true; // @21
    }
};
%%
auto a=in.ints();
int k=in.range(in.num(),1,100);
in.check(a.size()>=2 && a.size()<=60 && a.size()%2==0,"需要 2 至 60 个整数且长度为偶数。");
for(int x:a) in.range(x,-100000,100000);
return s.canArrange(a,k);
