class Solution {
public:
    int minJumps(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        unordered_map<int,vector<int>> groups; // @7
        for (int i = 0; i < n; ++i) { // @8
            groups[nums[i]].push_back(i); // @9
        }
        deque<int> q; // @11
        vector<int> dist(n); // @12
        dist[0] = 1; // @13
        q.push_back(0); // @14
        while (!q.empty()) { // @15
            int i = q.front(); q.pop_front(); // @16
            if (i == n - 1) { // @17
                return dist[i] - 1; // @18
            }
            vector<int> next; // @20
            if (i > 0) { // @21
                next.push_back(i-1); // @22
            }
            if (i + 1 < n) { // @24
                next.push_back(i+1); // @25
            }
            if (groups.contains(nums[i])) { // @27
                next.insert(next.end(),groups[nums[i]].begin(),groups[nums[i]].end()); // @28
                groups.erase(nums[i]); // @29
            }
            for (int j : next) { // @31
                if (dist[j] == 0) { // @32
                    dist[j] = dist[i] + 1; // @33
                    q.push_back(j); // @34
                }
            }
        }
        return -1; // @38
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && a.size()<=24,"数组长度无效。");
return s.minJumps(a);
