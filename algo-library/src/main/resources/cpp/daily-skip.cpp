class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temps) { // @5
        int n = int(temps.size()); // @6
        vector<int> ans = vector<int>(n); // @7
        for (int i = n - 2; i > -1; --i) { // @8
            int j = i + 1; // @9
            while (j < n && temps[j] <= temps[i]) { // @10
                if (ans[j] == 0) { // @11
                    j = n; // @12
                    break; // @13
                }
                j += ans[j]; // @15
            }
            if (j < n) { // @17
                ans[i] = j - i; // @18
            }
        }
        return ans; // @21
    }
};
%%
auto temps = in.ints();
return s.dailyTemperatures(temps);
