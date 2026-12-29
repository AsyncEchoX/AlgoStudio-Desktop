class Solution {
public:
    int minKBitFlips(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        int start = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            start |= nums[i] << i; // @9
        }
        int goal = (1 << n) - 1; // @11
        int window = (1 << k) - 1; // @12
        vector<int> dist(goal + 1); // @13
        fill(dist.begin(), dist.end(), -1); // @14
        dist[start] = 0; // @15
        deque<int> queue; // @16
        queue.push_back(start); // @17
        while (!queue.empty()) { // @18
            int state = queue.front(); queue.pop_front(); // @19
            if (state == goal) { // @20
                return dist[state]; // @21
            }
            for (int i = 0; i <= n - k; ++i) { // @23
                int next = state ^ (window << i); // @24
                if (dist[next] < 0) { // @25
                    dist[next] = dist[state] + 1; // @26
                    queue.push_back(next); // @27
                }
            }
        }
        return -1; // @31
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,12);
for(int z:a) in.range(z,0,1);
int b=in.range(in.num(),1,12);
in.check(b<=int(a.size()),"窗口宽度不能超过数组长度。");
return s.minKBitFlips(a, b);
