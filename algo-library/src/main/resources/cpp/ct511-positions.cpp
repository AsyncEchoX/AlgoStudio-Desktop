class Solution {
public:
    int minSwaps(vector<int>& data) { // @5
        vector<int> pos; // @6
        for (int i = 0; i < int(data.size()); ++i) { // @7
            if (data[i] == 1) { // @8
                pos.push_back(i); // @9
            }
        }
        int k = int(pos.size()); // @12
        int left = 0, kept = 0; // @13
        for (int right = 0; right < k; ++right) { // @14
            while (pos[right] - pos[left] >= k) { // @15
                ++left; // @16
            }
            kept = max(kept, right - left + 1); // @18
        }
        return k - kept; // @20
    }
};
%%
auto a = in.ints();
in.check(int(a.size()) >= 1 && int(a.size()) <= 80, "请输入 1 至 80 项。");
for (int x : a) in.range(x, 0, 1);
return s.minSwaps(a);
