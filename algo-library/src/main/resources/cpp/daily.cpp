class Solution {
public:
    vector<int> dailyTemperatures(const vector<int>& temperatures) { // @5
        vector<int> ans(temperatures.size(), 0); // @6
        vector<int> stack; // @7 用 vector 的尾部作为栈顶，栈中存放日期下标
        for (int i = 0; i < int(temperatures.size()); ++i) { // @8
            while (!stack.empty() && temperatures[i] > temperatures[stack.back()]) { // @9
                int j = stack.back(); // 取出栈顶日期，下标之差就是等待时间
                stack.pop_back(); // @10 删除已等到更暖一天的下标 j
                ans[j] = i - j; // @11
            }
            stack.push_back(i); // @13
        }
        return ans; // @15
    }
};
%%
return s.dailyTemperatures(in.ints());
