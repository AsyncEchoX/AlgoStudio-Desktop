class Solution {
public:
    int longestValidParentheses(const string& s) { // @5
        vector<int> st; // @6
        st.push_back(-1); // @7
        int best = 0; // @8
        for (int i = 0; i < int(s.size()); i++) { // @9
            if (s[i] == '(') { // @10
                st.push_back(i); // @11
            } else { // @12
                st.pop_back(); // @13
                if (st.empty()) { // @14
                    st.push_back(i); // @15
                } else { // @16
                    int boundary = st.back(); // @17
                    best = max(best, i - boundary); // @18
                }
            }
        }
        return best; // @22
    }
};
%%
auto text = in.line();
in.check(text.size() <= 80 && text.find_first_not_of("()") == string::npos, "仅接受至多 80 个圆括号");
return s.longestValidParentheses(text);
