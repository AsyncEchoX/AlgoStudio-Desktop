class Solution {
public:
    bool isBipartite(vector<vector<int>>& graph) { // @5
        vector<int> color = vector<int>(int(graph.size())); // @6
        deque<int> queue = deque<int>(); // @7
        for (int start = 0; start < int(graph.size()); ++start) { // @8
            if (color[start] != 0) { // @9
                continue; // @10
            }
            color[start] = 1; // @12
            queue.push_back(start); // @13
            while (int(queue.size()) > 0) { // @14
                int u = queue.front(); // @15
                queue.pop_front(); // @16
                for (int v : graph[u]) { // @17
                    if (color[v] == color[u]) { // @18
                        return false; // @19
                    }
                    if (color[v] == 0) { // @21
                        color[v] = 3 - color[u]; // @22
                        queue.push_back(v); // @23
                    }
                }
            }
        }
        return true; // @28
    }
};
%%
string rowText=in.line();
vector<vector<int>> graph;
for (size_t start=0; start<rowText.size();) {
    size_t pos=rowText.find("；",start);
    if (pos==string::npos) break;
    rowText.replace(pos,3,";");
    start=pos+1;
}
if (rowText!="[]") {
    size_t beginIn=0;
    for (size_t endIn=0;endIn<=rowText.size();endIn++) {
        if (endIn==rowText.size() || rowText[endIn]==';') {
            auto row=in.numbers(rowText.substr(beginIn,endIn-beginIn));
            in.check(row.size()<=64 && graph.size()<64,"每行最多 64 个整数，最多 64 行。");
            graph.push_back(row);
            beginIn=endIn+1;
        }
    }
}
in.check(int(graph.size()) <= 14, "最多 14 个顶点。"s);
vector<vector<bool>> edgesIn = vector<vector<bool>>(int(graph.size()), vector<bool>(int(graph.size())));
for (int iIn = 0; iIn < int(graph.size()); ++iIn) {
    for (int vIn : graph[iIn]) {
        in.check((0 <= vIn && vIn < int(graph.size())) && vIn != iIn, "请检查邻居编号，不允许自环。"s);
        in.check(!bool(edgesIn[iIn][vIn]), "邻居不能重复。"s);
        edgesIn[iIn][vIn] = true;
    }
}
for (int iIn = 0; iIn < int(graph.size()); ++iIn) {
    for (int vIn : graph[iIn]) {
        in.check(bool(edgesIn[vIn][iIn]), "每条无向边都应出现在两端的邻接表中。"s);
    }
}
return s.isBipartite(graph);
