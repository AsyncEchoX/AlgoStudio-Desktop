class Solution {
public:
    int minSwaps(vector<int>& data) { // @5
        int k = 0; // @6
        for (int i = 0; i < int(data.size()); ++i) { // @7
            k += data[i]; // @8
        }
        if (k == 0) { // @10
            return 0; // @11
        }
        int best = k; // @13
        int zeros = 0; // @14
        for (int right = 0; right < int(data.size()); ++right) { // @15
            zeros += 1 - data[right]; // @16
            if (right >= k) { // @17
                zeros -= 1 - data[right - k]; // @18
            }
            if (right + 1 >= k) { // @20
                best = min(best, zeros); // @21
            }
        }
        return best; // @24
    }
};
%%
auto a = in.ints();
in.check(int(a.size()) >= 1 && int(a.size()) <= 80, "请输入 1 至 80 项。");
for (int x : a) in.range(x, 0, 1);
return s.minSwaps(a);
