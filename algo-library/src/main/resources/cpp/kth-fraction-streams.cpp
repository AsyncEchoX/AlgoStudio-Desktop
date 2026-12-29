class Solution {
public:
    vector<int> kthSmallestPrimeFraction(vector<int>& arr, int k) { // @5
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @6
        for (int j = 1; j < int(arr.size()); ++j) { // @7
            int key = 1000000000 / arr[j]; // @8
            heap.push(vector<int>{key, 0, j}); // @9
        }
        for (int step = 0; step < k - 1; ++step) { // @11
            vector<int> cur = heap.top(); // @12
            heap.pop(); // @13
            int i = cur[1] + 1; // @14
            int j = cur[2]; // @15
            if (i < j) { // @16
                int key = static_cast<int>(static_cast<long long>(arr[i]) * 1000000000 / arr[j]); // @17
                heap.push(vector<int>{key, i, j}); // @18
            }
        }
        vector<int> answer = heap.top(); // @21
        return vector<int>{arr[answer[1]], arr[answer[2]]}; // @22
    }
};
%%
auto arr = in.ints();
auto k = in.num();
in.check(2 <= int(arr.size()) && int(arr.size()) <= 14, "arr 长度应在 2 到 14 之间。"s);
for (int item : arr) {
    in.check(1 <= item && item <= 30000, "arr 每个值应在 1 至 30000 之间。"s);
}
for (int z = 1; z < int(arr.size()); ++z) {
    in.check(arr[z - 1] < arr[z], "输入需要严格递增。"s);
}
in.check(arr[0] == 1, "第一项应为 1。"s);
for (int zIn = 1; zIn < int(arr.size()); ++zIn) {
    int dIn = 2;
    while (dIn * dIn <= arr[zIn]) {
        in.check(arr[zIn] % dIn != 0, "除首项外必须都是素数。"s);
        dIn += 1;
    }
}
in.check(1 <= k && k <= int(arr.size()) * (int(arr.size()) - 1) / 2, "k 不得超过可构造的分数个数。"s);
return s.kthSmallestPrimeFraction(arr, k);
