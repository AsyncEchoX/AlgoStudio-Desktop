class Solution {
public:
    vector<int> spans(const vector<int>& prices) { // @5
        int n = int(prices.size()); // @6
        vector<int> out(n); // @7
        for (int i = 0; i < n; i++) { // @8
            int j = i-1; // @9
            while (j>=0 && prices[j]<=prices[i]) { // @10
                j -= out[j]; // @11
            }
            out[i] = i-j; // @13
        }
        return out; // @15
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,1,100000);
return s.spans(a);
