class Solution {
public:
    bool canVisitAllRooms(vector<vector<int>>& rooms) { // @5
        int n = int(rooms.size()); // @6
        vector<int> seen(n); // @7
        seen[0] = 1; // @8
        int count = 1; // @9
        bool changed = true; // @10
        while (changed) { // @11
            changed = false; // @12
            for (int u = 0; u < n; ++u) { // @13
                if (seen[u] == 1) { // @14
                    for (int v : rooms[u]) { // @15
                        if (seen[v] == 0) { // @16
                            seen[v] = 1; // @17
                            count += 1; // @18
                            changed = true; // @19
                        }
                    }
                }
            }
        }
        return count == n; // @25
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
