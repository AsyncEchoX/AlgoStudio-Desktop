class Solution {
public:
    vector<int> killProcess(vector<int>& pid, vector<int>& ppid, int kill) { // @5
        int n = int(pid.size()); // @6
        unordered_map<int, vector<int>> children; // @7
        for (int i = 0; i < n; ++i) { // @8
            children[ppid[i]].push_back(pid[i]); // @9
        }
        unordered_set<int> dead; // @11
        deque<int> q; // @12
        q.push_back(kill); // @13
        while (!q.empty()) { // @14
            int u = q.front(); q.pop_front(); // @15
            dead.insert(u); // @16
            for (int child : children[u]) { // @17
                q.push_back(child); // @18
            }
        }
        vector<int> out; // @21
        for (int x : pid) { // @22
            if (dead.contains(x)) { // @23
                out.push_back(x); // @24
            }
        }
        return out; // @27
    }
};
%%
auto pid = in.ints();
auto ppid = in.ints();
int kill = in.num();
int n = in.range(int(pid.size()), 1, 16);
in.check(ppid.size() == pid.size(), "父子编号数组需要等长。");
map<int, int> parent;
int roots = 0;
for (int i = 0; i < n; ++i) {
    in.range(pid[i], 1, 100);
    parent[pid[i]] = ppid[i];
    if (ppid[i] == 0) roots++;
}
in.check(int(parent.size()) == n && roots == 1 && parent.contains(kill), "检查编号、根或目标。");
for (int x : pid) {
    for (int i = 0; i < n && x != 0; ++i) x = parent.contains(x) ? parent.at(x) : -1;
    in.check(x == 0, "父链必须到达根。");
}
return s.killProcess(pid, ppid, kill);
