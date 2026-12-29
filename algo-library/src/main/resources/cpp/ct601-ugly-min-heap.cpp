class Solution {
public:
    int nthUglyNumber(int n) { // @5
        priority_queue<int, vector<int>, greater<int>> heap = priority_queue<int, vector<int>, greater<int>>(); // @6
        unordered_set<int> seen = unordered_set<int>(); // @7
        vector<int> factors = vector<int>{2, 3, 5}; // @8
        heap.push(1); // @9
        seen.insert(1); // @10
        for (int step = 0; step < n - 1; ++step) { // @11
            int value = heap.top(); // @12
            heap.pop(); // @13
            for (int factor : factors) { // @14
                int nxt = value * factor; // @15
                if (!seen.contains(nxt)) { // @16
                    seen.insert(nxt); // @17
                    heap.push(nxt); // @18
                }
            }
        }
        return heap.top(); // @22
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 180, "n 取值为 1 至 180。"s);
return s.nthUglyNumber(n);
