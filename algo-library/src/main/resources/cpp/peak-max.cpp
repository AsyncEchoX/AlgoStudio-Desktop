class Solution {
public:
    int findPeakElement(vector<int>& a) { // @5
        int best = 0; // @6
        for (int i = 1; i < int(a.size()); i++) { // @7
            if (a[i] > a[best]) { // @8
                best = i; // @9
            }
        }
        return best; // @12
    }
};
%%
auto a=in.ints();
in.check(!a.empty() && adjacent_find(a.begin(),a.end())==a.end(),"数组非空且相邻高度不同");
return s.findPeakElement(a);
