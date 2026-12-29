class Solution {
public:
    vector<int> kthLargest(int k, vector<int>& initial, vector<int>& stream) { // @5
        priority_queue<int, vector<int>, greater<int>> heap = priority_queue<int, vector<int>, greater<int>>(); // @6
        for (int value : initial) { // @7
            heap.push(value); // @8
            if (int(heap.size()) > k) { // @9
                heap.pop(); // @10
            }
        }
        vector<int> result = vector<int>(); // @13
        for (int value : stream) { // @14
            heap.push(value); // @15
            if (int(heap.size()) > k) { // @16
                heap.pop(); // @17
            }
            result.push_back(heap.top()); // @19
        }
        return result; // @21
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
