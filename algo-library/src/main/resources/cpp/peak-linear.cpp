class Solution {
public:
    int findPeakElement(vector<int>& a) { // @5
        int n = int(a.size()); // @6
        for (int i = 1; i < n; i++) { // @7
            if (a[i - 1] > a[i]) { // @8
                return i - 1; // @9
            }
        }
        return n - 1; // @12
    }
};
%%
auto a=in.ints();
in.check(!a.empty() && adjacent_find(a.begin(),a.end())==a.end(),"数组非空且相邻高度不同");
return s.findPeakElement(a);
