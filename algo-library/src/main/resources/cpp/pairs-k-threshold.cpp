class Solution {
public:
    vector<vector<int>> kSmallestPairs(vector<int>& a, vector<int>& b, int k) { // @5
        int low = a[0] + b[0]; // @6
        int high = a[int(a.size()) - 1] + b[int(b.size()) - 1]; // @7
        while (low < high) { // @8
            int mid = low + (high - low) / 2; // @9
            int count = 0; // @10
            int j = int(b.size()) - 1; // @11
            for (int value : a) { // @12
                while (j >= 0 && value + b[j] > mid) { // @13
                    j -= 1; // @14
                }
                count += j + 1; // @16
            }
            if (count >= k) { // @18
                high = mid; // @19
            } else { // @20
                low = mid + 1; // @21
            }
        }
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @24
        for (int i = 0; i < int(a.size()); ++i) { // @25
            for (int j = 0; j < int(b.size()); ++j) { // @26
                int total = a[i] + b[j]; // @27
                if (total >= low) { // @28
                    break; // @29
                }
                heap.push(vector<int>{total, i, j}); // @31
            }
        }
        int start = int(b.size()); // @34
        for (int i = 0; i < int(a.size()); ++i) { // @35
            while (start > 0 && a[i] + b[start - 1] >= low) { // @36
                start -= 1; // @37
            }
            int j = start; // @39
            while (j < int(b.size()) && int(heap.size()) < k && a[i] + b[j] == low) { // @40
                heap.push(vector<int>{low, i, j}); // @41
                j += 1; // @42
            }
        }
        vector<vector<int>> result = vector<vector<int>>(); // @45
        while (int(heap.size()) > 0) { // @46
            vector<int> item = heap.top(); // @47
            heap.pop(); // @48
            result.push_back(vector<int>{a[item[1]], b[item[2]]}); // @49
        }
        return result; // @51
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
