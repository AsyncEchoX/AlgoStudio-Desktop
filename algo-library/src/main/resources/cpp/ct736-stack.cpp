class Solution {
public:
    vector<int> spans(const vector<int>& prices) { // @5
        int n = int(prices.size()); // @6
        vector<int> out(n); // @7
        vector<int> stack; // @8
        for (int i = 0; i < n; i++) { // @9
            while (!stack.empty() && prices[stack.back()] <= prices[i]) { // @10
                stack.pop_back(); // @11
            }
            int prev = stack.empty() ? -1 : stack.back(); // @13
            out[i] = i-prev; // @14
            stack.push_back(i); // @15
        }
        return out; // @17
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,1,100000);
return s.spans(a);
