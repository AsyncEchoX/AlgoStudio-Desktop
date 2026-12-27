class Solution {
public:
    int largestRectangleArea(const vector<int>& heights) { // @5
        vector<int> stack; // @6 末端为栈顶，栈内保存柱子的下标
        int n = int(heights.size()), best = 0; // @7
        for (int i = 0; i <= n; ++i) { // @8
            int h = i == n ? -1 : heights[i]; // @9
            while (!stack.empty() && heights[stack.back()] >= h) { // @10
                int j = stack.back(); stack.pop_back(); // @11 弹出需要确定右边界的柱子
                int left = stack.empty() ? -1 : stack.back(); // @12
                int width = i - left - 1; // @13
                best = max(best, heights[j] * width); // @14
            }
            if (i < n) { // @16
                stack.push_back(i); // @17
            }
        }
        return best; // @20
    }
};
%%
auto heights = in.ints();
for (int h : heights) in.range(h, 0, 10000);
return s.largestRectangleArea(heights);
