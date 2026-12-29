class Solution {
public:
    bool circularArrayLoop(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> next(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            int j = (i + nums[i] % n + n) % n; // @9
            next[i] = -1; // @10
            if (j != i && (nums[i] > 0) == (nums[j] > 0)) { // @11
                next[i] = j; // @12
            }
        }
        vector<int> degree(n); // @15
        for (int i = 0; i < n; ++i) { // @16
            if (next[i] >= 0) { // @17
                degree[next[i]] += 1; // @18
            }
        }
        int left = n; // @21
        deque<int> q; // @22
        for (int i = 0; i < n; ++i) { // @23
            if (degree[i] == 0) { // @24
                q.push_back(i); // @25
            }
        }
        while (!q.empty()) { // @28
            int u = q.front(); q.pop_front(); // @29
            left -= 1; // @30
            int v = next[u]; // @31
            if (v >= 0) { // @32
                degree[v] -= 1; // @33
                if (degree[v] == 0) { // @34
                    q.push_back(v); // @35
                }
            }
        }
        return left > 0; // @39
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=36,"数据尺寸无效。");
for(int x:a) in.range(x,-2147483648,2147483647);
for(int x:a)in.check(x!=0,"步数必须非零。");
return s.circularArrayLoop(a);
