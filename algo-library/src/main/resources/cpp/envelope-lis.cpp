class Solution {
public:
    int maxEnvelopes(vector<vector<int>>& envelopes) { // @5
        sort(envelopes.begin(), envelopes.end(), [](const auto& x, const auto& y) { return x[0] == y[0] ? x[1] > y[1] : x[0] < y[0]; }); // @6
        vector<int> tails = vector<int>(); // @7
        for (const auto& envelope : envelopes) { // @8
            int height = envelope[1]; // @9
            int left = 0; // @10
            int right = int(tails.size()); // @11
            while (left < right) { // @12
                int mid = (left + right) / 2; // @13
                if (tails[mid] < height) { // @14
                    left = mid + 1; // @15
                } else { // @16
                    right = mid; // @17
                }
            }
            if (left == int(tails.size())) { // @20
                tails.push_back(height); // @21
            } else { // @22
                tails[left] = height; // @23
            }
        }
        return int(tails.size()); // @26
    }
};
%%
auto envelopes = in.grid();
in.check(int(envelopes.size()) <= 40, "最多 40 个信封。"s);
for (const auto& entryIn : envelopes) {
    in.check(int(entryIn.size()) == 2 && (1 <= entryIn[0] && entryIn[0] <= 1000000) && (1 <= entryIn[1] && entryIn[1] <= 1000000), "每个信封需要正整数宽度和高度，各不超过一百万。"s);
}
return s.maxEnvelopes(envelopes);
