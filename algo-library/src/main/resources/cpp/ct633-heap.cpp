class Solution {
public:
    int furthestBuilding(vector<int>& heights, int bricks, int ladders) { // @5
        int n = int(heights.size()); // @6
        priority_queue<int,vector<int>,greater<int>> heap; // @7
        for (int i = 0; i < n - 1; ++i) { // @8
            int gap = heights[i + 1] - heights[i]; // @9
            if (gap > 0) { // @10
                heap.push(gap); // @11
                if (int(heap.size()) > ladders) { // @12
                    bricks -= heap.top(); heap.pop(); // @13
                }
                if (bricks < 0) { // @15
                    return i; // @16
                }
            }
        }
        return n - 1; // @20
    }
};
%%
auto a=in.ints();
in.check(!a.empty() && a.size()<=18,"建筑数无效。");
for(int x:a) in.range(x,1,100);
int b=in.range(in.num(),0,1000), k=in.range(in.num(),0,18);
return s.furthestBuilding(a,b,k);
