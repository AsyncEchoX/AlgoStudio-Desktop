class Solution {
public:
    int findMaximizedCapital(int k, int w, vector<int>& profits, vector<int>& capital) { // @5
        int n = int(profits.size()); // @6
        vector<int> order(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            order[i] = i; // @9
        }
        stable_sort(order.begin(), order.end(), [&](int a, int b) { return capital[a] < capital[b]; }); // @11
        priority_queue<int> heap; // @12
        int next = 0; // @13
        for (int turn = 0; turn < k; ++turn) { // @14
            while (next < n && capital[order[next]] <= w) { // @15
                int id = order[next]; // @16
                heap.push(profits[id]); // @17
                next += 1; // @18
            }
            if (heap.empty()) { // @20
                break; // @21
            }
            int gain = heap.top(); heap.pop(); // @23
            w += gain; // @24
        }
        return w; // @26
    }
};
%%
int k=in.range(in.num(),0,100);
int w=in.range(in.num(),0,1000000000);
auto p=in.ints();
in.check(int(p.size())>=1 && int(p.size())<=9,"数据尺寸无效。");
for(int x:p) in.range(x,0,10000);
auto c=in.ints();
in.check(int(c.size())>=1 && int(c.size())<=9,"数据尺寸无效。");
for(int x:c) in.range(x,0,1000000000);
in.check(int(p.size()) == int(c.size()),"项目门槛与利润数量必须相同。");
return s.findMaximizedCapital(k,w,p,c);
