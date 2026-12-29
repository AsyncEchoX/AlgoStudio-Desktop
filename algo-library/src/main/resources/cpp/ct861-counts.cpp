class Solution {
public:
    int arrayPairSum(vector<int>& a) { // @5
        map<int,int> freq; // @6
        for (int x:a) { // @7
            freq[x]++; // @8
        }
        int odd = 0; // @10
        int total = 0; // @11
        for (const auto& [x,n]:freq) { // @12
            int count = n; // @13
            int take = (count+1-odd)/2; // @14
            total += take*x; // @15
            odd = (odd+count)%2; // @16
        }
        return total; // @18
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=40 && int(a.size())%2==0,"数量应为 2 至 40 项且为偶数。");
for(int x:a) in.range(x,-10000,10000);
return s.arrayPairSum(a);
