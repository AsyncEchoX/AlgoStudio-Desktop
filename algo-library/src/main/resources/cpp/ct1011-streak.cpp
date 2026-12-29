class Solution {
public:
    bool containsPattern(vector<int>& arr, int m, int k) { // @5
        int need=m*(k-1); // @6
        int streak=0; // @7
        for (int i=m; i<int(arr.size()); i++) { // @8
            if (arr[i]==arr[i-m]) { // @9
                streak++; // @10
            } else { // @11
                streak=0; // @12
            }
            if (streak>=need) { // @14
                return true; // @15
            }
        }
        return false; // @18
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=100,"数量应为 2 至 100 项。");
for(int x:a) in.range(x,1,100);
int m=in.range(in.num(),1,100); return s.containsPattern(a,m,in.range(in.num(),2,100));
