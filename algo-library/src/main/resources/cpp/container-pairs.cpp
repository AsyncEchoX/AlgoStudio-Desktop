class Solution {
public:
    long long maxArea(vector<int>& height) { // @5
        long long best = static_cast<long long>(0); // @6
        for (int left = 0; left < int(height.size()); ++left) { // @7
            for (int right = left + 1; right < int(height.size()); ++right) { // @8
                int level = std::min(height[left], height[right]); // @9
                long long area = static_cast<long long>(level) * (right - left); // @10
                best = std::max(best, area); // @11
            }
        }
        return best; // @14
    }
};
%%
auto height = in.ints();
in.check(0 <= int(height.size()) && int(height.size()) <= 128, "height 长度应在 0 到 128 之间。"s);
for (int item : height) {
    in.check(0 <= item && item <= 2147483647, "height 每个值应在 0 至 2147483647 之间。"s);
}
return s.maxArea(height);
