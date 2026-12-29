class Solution {
public:
    void duplicateZeros(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        deque<int> q; // @7
        for (int i = 0; i < n; ++i) { // @8
            int x = nums[i]; // @9
            q.push_back(x); // @10
            if (x == 0) { // @11
                q.push_back(0); // @12
            }
            nums[i] = q.front(); q.pop_front(); // @14
        }
        return; // @16
    }
};
%%
auto a=in.ints();
in.check(!a.empty() && a.size()<=32,"数组长度无效。");
for(int x:a) in.range(x,0,9);
s.duplicateZeros(a); return a;
