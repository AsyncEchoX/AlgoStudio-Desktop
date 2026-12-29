class Solution {
public:
    int minJumps(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        deque<int> q; // @7
        vector<int> dist(n); // @8
        dist[0] = 1; // @9
        q.push_back(0); // @10
        while (!q.empty()) { // @11
            int i = q.front(); q.pop_front(); // @12
            if (i == n - 1) { // @13
                return dist[i] - 1; // @14
            }
            for (int j = 0; j < n; ++j) { // @16
                if (dist[j] == 0 && (abs(i - j) == 1 || nums[i] == nums[j])) { // @17
                    dist[j] = dist[i] + 1; // @18
                    q.push_back(j); // @19
                }
            }
        }
        return -1; // @23
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && a.size()<=24,"数组长度无效。");
return s.minJumps(a);
