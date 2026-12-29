class Solution {
public:
    long long trap(vector<int>& h) { // @5
        vector<int> st; // @6
        long long water = 0; // @7
        for (int r = 0; r < int(h.size()); r++) { // @8
            while (!st.empty() && h[r] > h[st.back()]) { // @9
                int bottom = st.back(); st.pop_back(); // @10
                if (st.empty()) break; // @11
                int l = st.back(); // @12
                int height = min(h[l], h[r]) - h[bottom]; // @13
                water += 1LL * height * (r-l-1); // @14
            }
            st.push_back(r); // @16
        }
        return water; // @18
    }
};
%%
auto a = in.ints();
for (int x : a) in.check(x >= 0, "高度应非负");
return s.trap(a);
