class Solution {
public:
    vector<int> maxSlidingWindow(const vector<int>& a, int k) { // @5
        priority_queue<pair<int,int>> pq; // @6
        vector<int> ans(int(a.size())-k+1); // @7
        for (int i = 0; i < int(a.size()); i++) { // @8
            int left = i - k + 1; // @9
            pq.emplace(a[i],i); // @10
            while (pq.top().second < left) { // @11
                pq.pop(); // @12
            }
            if (left >= 0) { // @14
                ans[left] = pq.top().first; // @15
            }
        }
        return ans; // @18
    }
};
%%
auto a = in.ints();
in.check(!a.empty(), "数组必须非空");
int k = in.range(in.num(), 1, int(a.size()));
return s.maxSlidingWindow(a, k);
