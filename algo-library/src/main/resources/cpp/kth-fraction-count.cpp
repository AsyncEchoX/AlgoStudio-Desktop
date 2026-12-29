class Solution {
public:
    vector<int> kthSmallestPrimeFraction(vector<int>& arr, int k) { // @5
        int scale = 1000000000; // @6
        int low = 0; // @7
        int high = scale; // @8
        while (low < high) { // @9
            int mid = low + (high - low) / 2; // @10
            int size = 0; // @11
            int count = 0; // @12
            for (int j = 1; j < int(arr.size()); ++j) { // @13
                while (size < j && static_cast<long long>(arr[size]) * scale <= static_cast<long long>(mid) * arr[j]) { // @14
                    size += 1; // @15
                }
                count += size; // @17
            }
            if (count >= k) { // @19
                high = mid; // @20
            } else { // @21
                low = mid + 1; // @22
            }
        }
        int size = 0; // @25
        int top = 0; // @26
        int bottom = 1; // @27
        for (int j = 1; j < int(arr.size()); ++j) { // @28
            while (size < j && static_cast<long long>(arr[size]) * scale <= static_cast<long long>(low) * arr[j]) { // @29
                size += 1; // @30
            }
            if (size > 0 && arr[size - 1] * bottom > top * arr[j]) { // @32
                top = arr[size - 1]; // @33
                bottom = arr[j]; // @34
            }
        }
        return vector<int>{top, bottom}; // @37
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
