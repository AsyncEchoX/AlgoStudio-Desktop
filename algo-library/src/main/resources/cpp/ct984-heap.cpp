class Solution {
public:
    int largestSumAfterKNegations(vector<int>& a,int k) { // @5
        int sum = 0; // @6
        priority_queue<int,vector<int>,greater<int>> heap; // @7
        for (int x:a) { // @8
            heap.push(x); // @9
            sum += x; // @10
        }
        for (int i=0;i<k;i++) { // @12
            int x = heap.top(); heap.pop(); // @13
            sum -= 2*x; // @14
            heap.push(-x); // @15
        }
        return sum; // @17
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数量应为 1 至 24 项。");
for(int x:a) in.range(x,-100,100);
return s.largestSumAfterKNegations(a,in.range(in.num(),1,30));
