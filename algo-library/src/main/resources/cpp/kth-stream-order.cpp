class Solution {
public:
    vector<int> kthLargest(int k, vector<int>& initial, vector<int>& stream) { // @5
        vector<int> best = vector<int>(); // @6
        vector<int> result = vector<int>(); // @7
        for (int i = 0; i < int(initial.size()) + int(stream.size()); ++i) { // @8
            int value = i < int(initial.size()) ? initial[i] : stream[i - int(initial.size())]; // @9
            int left = 0; // @10
            int right = int(best.size()); // @11
            while (left < right) { // @12
                int mid = (left + right) / 2; // @13
                if (best[mid] > value) { // @14
                    left = mid + 1; // @15
                } else { // @16
                    right = mid; // @17
                }
            }
            if (left < k) { // @20
                best.insert(best.begin() + left, value); // @21
                if (int(best.size()) > k) { // @22
                    best.pop_back(); // @23
                }
            }
            if (i >= int(initial.size())) { // @26
                result.push_back(best[k - 1]); // @27
            }
        }
        return result; // @30
    }
};
%%
auto k = in.num();
auto initial = in.ints();
auto stream = in.ints();
in.check(0 <= int(initial.size()) && int(initial.size()) <= 24, "initial 长度应在 0 到 24 之间。"s);
for (int item : initial) {
    in.check(-2147483648LL <= item && item <= 2147483647, "initial 每个值应在 -2147483648 至 2147483647 之间。"s);
}
in.check(0 <= int(stream.size()) && int(stream.size()) <= 30, "stream 长度应在 0 到 30 之间。"s);
for (int item : stream) {
    in.check(-2147483648LL <= item && item <= 2147483647, "stream 每个值应在 -2147483648 至 2147483647 之间。"s);
}
in.check(1 <= k && k <= int(initial.size()) + 1, "k 至少为 1，第一次新增后要能确定第 k 大。"s);
return s.kthLargest(k, initial, stream);
