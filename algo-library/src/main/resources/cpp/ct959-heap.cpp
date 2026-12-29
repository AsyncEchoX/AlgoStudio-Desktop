class Solution {
public:
    int lastStoneWeight(vector<int>& stones) { // @5
        int n = int(stones.size()); // @6
        priority_queue<int> heap; // @7
        for (int w : stones) { // @8
            heap.push(w); // @9
        }
        while (heap.size() > 1) { // @11
            int x = heap.top(); heap.pop(); // @12
            int y = heap.top(); heap.pop(); // @13
            if (x > y) { // @14
                heap.push(x - y); // @15
            }
        }
        if (heap.empty()) { // @18
            return 0; // @19
        }
        return heap.top(); // @21
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=30,"数据尺寸无效。");
for(int x:a) in.range(x,1,1000);
return s.lastStoneWeight(a);
