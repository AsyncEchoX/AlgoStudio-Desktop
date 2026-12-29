class Solution {
public:
    int minJump(vector<int>& jump) { // @5
        int n = int(jump.size()); // @6
        vector<int> dist(n); // @7
        dist[0] = 1; // @8
        deque<int> q; // @9
        q.push_back(0); // @10
        int left = 1; // @11
        while (!q.empty()) { // @12
            int i = q.front(); q.pop_front(); // @13
            int right = i + jump[i]; // @14
            if (right >= n) { // @15
                return dist[i]; // @16
            }
            if (dist[right] == 0) { // @18
                dist[right] = dist[i] + 1; // @19
                q.push_back(right); // @20
            }
            while (left < i) { // @22
                if (dist[left] == 0) { // @23
                    dist[left] = dist[i] + 1; // @24
                    q.push_back(left); // @25
                }
                ++left; // @27
            }
        }
        return -1; // @30
    }
};
%%
auto a = in.ints();
in.range(int(a.size()), 1, 16);
for (int x : a) in.range(x, 1, 100);
return s.minJump(a);
