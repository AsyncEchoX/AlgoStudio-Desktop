class Solution {
public:
    vector<int> replaceElements(vector<int>& arr) { // @5
        int n = arr.size(); // @6
        for (int i=0;i<n;i++) { // @7
            int best = -1; // @8
            for (int j=i+1;j<n;j++) { // @9
                best = max(best,arr[j]); // @10
            }
            arr[i] = best; // @12
        }
        return arr; // @14
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=20,"数量应为 1 至 20 项。");
for(int x:a) in.range(x,1,100000);
return s.replaceElements(a);
