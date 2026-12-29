class Solution {
public:
    int smallestDistancePair(vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        sort(nums.begin(),nums.end()); // @7
        priority_queue<array<int,3>,vector<array<int,3>>,greater<>> heap; // @8
        for (int i = 0; i < n - 1; ++i) { // @9
            heap.push({nums[i+1]-nums[i],i,i+1}); // @10
        }
        int answer = 0; // @12
        for (int t = 0; t < k; ++t) { // @13
            auto item = heap.top(); heap.pop(); // @14
            answer = item[0]; // @15
            int i = item[1]; // @16
            int j = item[2] + 1; // @17
            if (j < n) { // @18
                heap.push({nums[j]-nums[i],i,j}); // @19
            }
        }
        return answer; // @22
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=16,"数据尺寸无效。");
for(int x:a) in.range(x,0,1000000);
int k=in.range(in.num(),1,120);
in.check(2 * k <= int(a.size()) * (int(a.size()) - 1),"数对数量不足。");
return s.smallestDistancePair(a,k);
