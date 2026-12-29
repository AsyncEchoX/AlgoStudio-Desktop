class Solution {
public:
    vector<int> finalPrices(const vector<int>& prices) { // @5
        vector<int> out=prices; // @6
        int n=prices.size(); // @7
        vector<int> st; // @8
        for (int i=0;i<n;i++) { // @9
            while (!st.empty() && prices[st.back()]>=prices[i]) { // @10
                int j=st.back(); // @11
                st.pop_back(); // 移除已取出的栈顶。
                out[j]-=prices[i]; // @12
            }
            st.push_back(i); // @14
        }
        return out; // @16
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,1,1000);
return s.finalPrices(a);
