class Solution {
public:
    vector<int> nextGreaterElement(const vector<int>& nums1, const vector<int>& nums2) { // @5
        vector<int> stack; // @6 用末端作为栈顶，从右向左维护仍可成为答案的值
        unordered_map<int, int> next; // @7
        for (int i = int(nums2.size()) - 1; i >= 0; --i) { // @8
            int x = nums2[i]; // @9
            while (!stack.empty() && stack.back() <= x) { // @10
                int old = stack.back(); stack.pop_back(); // @11 取出被 x 遮挡的候选
            }
            int answer = stack.empty() ? -1 : stack.back(); // @13
            next[x] = answer; // @14
            stack.push_back(x); // @15
        }
        vector<int> ans(nums1.size()); // @17
        for (int i = 0; i < int(ans.size()); ++i) { // @18
            ans[i] = next.at(nums1[i]); // @19
        }
        return ans; // @21
    }
};
%%
auto a = in.ints();
auto b = in.ints();
unordered_set<int> seen;
for (int x : b) in.check(seen.insert(x).second, "第二行元素必须互不相同");
for (int x : a) in.check(seen.erase(x) == 1, "第一行须为第二行的无重复子集");
return s.nextGreaterElement(a, b);
