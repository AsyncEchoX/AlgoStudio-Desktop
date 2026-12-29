class Solution {
public:
    bool canVisitAllRooms(vector<vector<int>>& rooms) { // @5
        int n = int(rooms.size()); // @6
        vector<int> seen(n); // @7
        seen[0] = 1; // @8
        int count = 1; // @9
        deque<int> q; // @10
        q.push_back(0); // @11
        while (!q.empty()) { // @12
            int u = q.front(); q.pop_front(); // @13
            for (int v : rooms[u]) { // @14
                if (seen[v] == 0) { // @15
                    seen[v] = 1; // @16
                    count += 1; // @17
                    q.push_back(v); // @18
                }
            }
        }
        return count == n; // @22
    }
};
%%
int n = in.range(in.num(), 1, 16);
vector<vector<int>> rooms(n);
for (auto& row : rooms) {
    row = in.ints();
    set<int> keys;
    for (int x : row) in.check(keys.insert(in.range(x, 0, n-1)).second, "同一房间的钥匙不能重复。");
}
return s.canVisitAllRooms(rooms);
