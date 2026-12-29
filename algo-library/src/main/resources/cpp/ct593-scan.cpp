class Solution {
public:
    vector<int> nextGreaterElement(const vector<int>& nums1, const vector<int>& nums2) { // @5
        vector<int> ans(nums1.size()); // @6
        int n = int(nums2.size()); // @7
        for (int i = 0; i < int(nums1.size()); i++) { // @8
            int x = nums1[i]; // @9
            int j = 0; // @10
            while (nums2[j] != x) { // @11
                j++; // @12
            }
            j++; // @14
            while (j < n && nums2[j] <= x) { // @15
                j++; // @16
            }
            ans[i] = j < n ? nums2[j] : -1; // @18
        }
        return ans; // @20
    }
};
%%
auto a = in.ints();
auto b = in.ints();
unordered_set<int> seen;
for (int x : b) in.check(seen.insert(x).second, "第二行元素必须互不相同");
for (int x : a) in.check(seen.erase(x) == 1, "第一行须为第二行的无重复子集");
return s.nextGreaterElement(a, b);
