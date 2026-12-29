class Solution {
public:
    int longestWPI(vector<int>& hours) { // @5
        int n = int(hours.size()); // @6
        int best = 0; // @7
        vector<int> prefix(n + 1); // @8
        for (int i = 0; i < n; ++i) { // @9
            int score = hours[i] > 8 ? 1 : -1; // @10
            prefix[i + 1] = prefix[i] + score; // @11
        }
        vector<int> stack; // @13
        for (int i = 0; i < n + 1; ++i) { // @14
            if (stack.empty() || prefix[stack.back()] > prefix[i]) { // @15
                stack.push_back(i); // @16
            }
        }
        for (int right = n; right >= 0; --right) { // @19
            while (!stack.empty() && prefix[stack.back()] < prefix[right]) { // @20
                int left = stack.back(); stack.pop_back(); // @21
                best = max(best, right - left); // @22
            }
        }
        return best; // @25
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=36,"数据尺寸无效。");
for(int x:a) in.range(x,0,24);
return s.longestWPI(a);
