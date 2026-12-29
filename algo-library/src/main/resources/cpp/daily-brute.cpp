class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temps) { // @5
        vector<int> ans = vector<int>(int(temps.size())); // @6
        for (int i = 0; i < int(temps.size()); ++i) { // @7
            for (int j = i + 1; j < int(temps.size()); ++j) { // @8
                if (temps[j] > temps[i]) { // @9
                    ans[i] = j - i; // @10
                    break; // @11
                }
            }
        }
        return ans; // @15
    }
};
%%
auto temps = in.ints();
return s.dailyTemperatures(temps);
