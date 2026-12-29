class Solution {
public:
    int woodCut(vector<int>& wood, int k) { // @5
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @6
        for (int i = 0; i < int(wood.size()); ++i) { // @7
            heap.push(vector<int>{-wood[i], i, 1}); // @8
        }
        int length = 0; // @10
        for (int step = 0; step < k; ++step) { // @11
            vector<int> item = heap.top(); // @12
            heap.pop(); // @13
            length = -item[0]; // @14
            if (length == 0) { // @15
                return 0; // @16
            }
            int index = item[1]; // @18
            int count = item[2] + 1; // @19
            heap.push(vector<int>{-(wood[index] / count), index, count}); // @20
        }
        return length; // @22
    }
};
%%
auto wood = in.ints();
auto k = in.num();
in.check(1 <= int(wood.size()) && int(wood.size()) <= 24, "wood 长度应在 1 到 24 之间。"s);
for (int item : wood) {
    in.check(1 <= item && item <= 1000000000, "wood 每个值应在 1 至 1000000000 之间。"s);
}
in.check(1 <= k && k <= 100, "k 取值为 1 至 100。"s);
return s.woodCut(wood, k);
