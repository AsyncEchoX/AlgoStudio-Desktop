class Solution {
public:
    bool isBipartite(vector<vector<int>>& graph) { // @5
        vector<int> parent = vector<int>(int(graph.size())); // @6
        vector<int> size = vector<int>(int(graph.size())); // @7
        for (int i = 0; i < int(graph.size()); ++i) { // @8
            parent[i] = i; // @9
            size[i] = 1; // @10
        }
        for (int u = 0; u < int(graph.size()); ++u) { // @12
            for (int v : graph[u]) { // @13
                int a = leader(parent, u); // @14
                int bRoot = leader(parent, v); // @15
                if (a == bRoot) { // @16
                    return false; // @17
                }
                int first = leader(parent, graph[u][0]); // @19
                if (bRoot == first) { // @20
                    continue; // @21
                }
                if (size[first] >= size[bRoot]) { // @23
                    parent[bRoot] = first; // @24
                    size[first] += size[bRoot]; // @25
                } else { // @26
                    parent[first] = bRoot; // @27
                    size[bRoot] += size[first]; // @28
                }
            }
        }
        return true; // @32
    }

    int leader(vector<int>& parent, int x) { // @35
        while (parent[x] != x) { // @36
            parent[x] = parent[parent[x]]; // @37
            x = parent[x]; // @38
        }
        return x; // @40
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
