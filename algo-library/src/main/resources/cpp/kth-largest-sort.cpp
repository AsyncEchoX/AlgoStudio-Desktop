class Solution {
public:
    int findKthLargest(vector<int>& a, int k) { // @5
        int at = int(a.size()) - k; // @6
        sort(a.begin(), a.end()); // @7
        return a[at]; // @8
    }
};
%%
auto a = in.ints();
in.check(!a.empty(), "数组必须非空");
int k = in.range(in.num(), 1, int(a.size()));
return s.findKthLargest(a, k);
