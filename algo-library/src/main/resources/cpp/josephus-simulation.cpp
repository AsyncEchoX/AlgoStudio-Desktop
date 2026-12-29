class Solution {
public:
    int lastRemaining(int n, int m) { // @5
        if (n == 1) { // @6
            return 0; // @7
        }
        vector<int> circle = vector<int>(); // @9
        for (int i = 0; i < n; ++i) { // @10
            circle.push_back(i); // @11
        }
        int pos = 0; // @13
        while (int(circle.size()) > 1) { // @14
            pos = (pos + m - 1) % int(circle.size()); // @15
            circle.erase(circle.begin() + pos); // @16
        }
        return circle[0]; // @18
    }
};
%%
auto n = in.num();
auto m = in.num();
in.check(1 <= n && n <= 96, "n 取值为 1 至 96。"s);
in.check(1 <= m && m <= 10000000, "m 取值为 1 至 10000000。"s);
return s.lastRemaining(n, m);
