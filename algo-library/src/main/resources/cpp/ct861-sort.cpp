class Solution {
public:
    int arrayPairSum(vector<int>& a) { // @5
        int total = 0; // @6
        sort(a.begin(),a.end()); // @7
        for (int i=0;i<int(a.size());i+=2) { // @8
            total += a[i]; // @9
        }
        return total; // @11
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=40 && int(a.size())%2==0,"数量应为 2 至 40 项且为偶数。");
for(int x:a) in.range(x,-10000,10000);
return s.arrayPairSum(a);
