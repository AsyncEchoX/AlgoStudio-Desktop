class Solution {
public:
    bool isBipartite(vector<vector<int>>& graph) { // @5
        vector<int> color = vector<int>(int(graph.size())); // @6
        for (int start = 0; start < int(graph.size()); ++start) { // @7
            if (color[start] == 0) { // @8
                bool ok = paint(graph, start, 1, color); // @9
                if (!ok) { // @10
                    return false; // @11
                }
            }
        }
        return true; // @15
    }

    bool paint(vector<vector<int>>& graph, int u, int need, vector<int>& color) { // @18
        if (color[u] != 0) { // @19
            return color[u] == need; // @20
        }
        color[u] = need; // @22
        for (int v : graph[u]) { // @23
            bool ok = paint(graph, v, 3 - need, color); // @24
            if (!ok) { // @25
                return false; // @26
            }
        }
        return true; // @29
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
