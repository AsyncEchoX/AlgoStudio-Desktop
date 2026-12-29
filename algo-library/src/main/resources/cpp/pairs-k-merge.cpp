class Solution {
public:
    vector<vector<int>> kSmallestPairs(vector<int>& a, vector<int>& b, int k) { // @5
        bool rows = int(a.size()) <= int(b.size()); // @6
        int size = std::min(k, std::min(int(a.size()), int(b.size()))); // @7
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @8
        for (int p = 0; p < size; ++p) { // @9
            int i = rows ? p : 0; // @10
            int j = rows ? 0 : p; // @11
            heap.push(vector<int>{a[i] + b[j], i, j}); // @12
        }
        vector<vector<int>> result = vector<vector<int>>(); // @14
        while (int(result.size()) < k) { // @15
            vector<int> item = heap.top(); // @16
            heap.pop(); // @17
            int i = item[1]; // @18
            int j = item[2]; // @19
            result.push_back(vector<int>{a[i], b[j]}); // @20
            if (rows) { // @21
                j += 1; // @22
            } else { // @23
                i += 1; // @24
            }
            if (i < int(a.size()) && j < int(b.size())) { // @26
                heap.push(vector<int>{a[i] + b[j], i, j}); // @27
            }
        }
        return result; // @30
    }
};
%%
auto a = in.ints();
auto b = in.ints();
auto k = in.num();
in.check(1 <= int(a.size()) && int(a.size()) <= 14, "a 长度应在 1 到 14 之间。"s);
for (int item : a) {
    in.check(-100000000 <= item && item <= 100000000, "a 每个值应在 -100000000 至 100000000 之间。"s);
}
for (int z = 1; z < int(a.size()); ++z) {
    in.check(a[z - 1] <= a[z], "输入需要非递减。"s);
}
in.check(1 <= int(b.size()) && int(b.size()) <= 14, "b 长度应在 1 到 14 之间。"s);
for (int item : b) {
    in.check(-100000000 <= item && item <= 100000000, "b 每个值应在 -100000000 至 100000000 之间。"s);
}
for (int z = 1; z < int(b.size()); ++z) {
    in.check(b[z - 1] <= b[z], "输入需要非递减。"s);
}
in.check((1 <= k && k <= int(a.size()) * int(b.size())) && k <= 50, "k 应在 1 至 50 之间且不超过组合总数。"s);
return s.kSmallestPairs(a, b, k);
