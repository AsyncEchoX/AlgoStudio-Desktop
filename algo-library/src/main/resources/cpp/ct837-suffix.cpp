class Solution {
public:
    vector<int> replaceElements(vector<int>& arr) { // @5
        int best = -1; // @6
        for (int i=int(arr.size())-1;i>=0;i--) { // @7
            int old = arr[i]; // @8
            arr[i] = best; // @9
            best = max(best,old); // @10
        }
        return arr; // @12
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=20,"数量应为 1 至 20 项。");
for(int x:a) in.range(x,1,100000);
return s.replaceElements(a);
