class Solution {
public:
    vector<int> lexicalOrder(int n) { // @5
        vector<int> ans = vector<int>(); // @6
        int current = 1; // @7
        for (int i = 0; i < n; ++i) { // @8
            ans.push_back(current); // @9
            if (i + 1 == n) { // @10
                break; // @11
            }
            if (current * 10 <= n) { // @13
                current *= 10; // @14
            } else { // @15
                while (current % 10 == 9 || current + 1 > n) { // @16
                    current /= 10; // @17
                }
                current += 1; // @19
            }
        }
        return ans; // @22
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 160, "n 取值为 1 至 160。"s);
return s.lexicalOrder(n);
