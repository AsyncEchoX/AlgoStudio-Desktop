class Solution {
public:
    int largestRectangleArea(vector<int>& heights) { // @5
        int best = 0; // @6
        for (int left = 0; left < int(heights.size()); ++left) { // @7
            int height = heights[left]; // @8
            for (int right = left; right < int(heights.size()); ++right) { // @9
                height = std::min(height, heights[right]); // @10
                int area = height * (right - left + 1); // @11
                best = std::max(best, area); // @12
            }
        }
        return best; // @15
    }
};
%%
auto heights = in.ints();
in.check(0 <= int(heights.size()) && int(heights.size()) <= 128, "heights 长度应在 0 到 128 之间。"s);
for (int item : heights) {
    in.check(0 <= item && item <= 10000, "heights 每个值应在 0 至 10000 之间。"s);
}
return s.largestRectangleArea(heights);
