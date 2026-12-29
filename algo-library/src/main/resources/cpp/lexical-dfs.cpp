class Solution {
public:
    vector<int> lexicalOrder(int n) { // @5
        vector<int> ans = vector<int>(); // @6
        for (int first = 1; first < std::min(n, 9) + 1; ++first) { // @7
            visit(first, n, ans); // @8
        }
        return ans; // @10
    }

    void visit(int prefix, int n, vector<int>& ans) { // @13
        ans.push_back(prefix); // @14
        for (int d = 0; d < 10; ++d) { // @15
            int value = prefix * 10 + d; // @16
            if (value > n) { // @17
                break; // @18
            }
            visit(value, n, ans); // @20
        }
        return; // @22
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 160, "n 取值为 1 至 160。"s);
return s.lexicalOrder(n);
