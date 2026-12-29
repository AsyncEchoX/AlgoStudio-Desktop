class Solution {
public:
    vector<double> calcEquation(vector<string>& edges, vector<double>& ratios, vector<string>& queries) { // @5
        unordered_map<string, int> ids = unordered_map<string, int>(); // @6
        for (const auto& name : edges) { // @7
            if (!ids.contains(name)) { // @8
                ids[name] = int(ids.size()); // @9
            }
        }
        int n = int(ids.size()); // @12
        vector<vector<double>> graph = vector<vector<double>>(n, vector<double>(n)); // @13
        for (int i = 0; i < int(ratios.size()); ++i) { // @14
            int a = ids[edges[2 * i]]; // @15
            int b = ids[edges[2 * i + 1]]; // @16
            graph[a][b] = ratios[i]; // @17
            graph[b][a] = 1.0 / ratios[i]; // @18
        }
        vector<double> result = vector<double>(int(queries.size()) / 2); // @20
        for (int i = 0; i < int(result.size()); ++i) { // @21
            string first = queries[2 * i]; // @22
            string second = queries[2 * i + 1]; // @23
            result[i] = -1.0; // @24
            bool unknown = !ids.contains(first) || !ids.contains(second); // @25
            if (unknown) { // @26
                continue; // @27
            }
            int source = ids[first]; // @29
            int target = ids[second]; // @30
            vector<double> value = vector<double>(n); // @31
            value[source] = 1.0; // @32
            deque<int> queue = deque<int>(); // @33
            queue.push_back(source); // @34
            while (int(queue.size()) > 0) { // @35
                int cur = queue.front(); // @36
                queue.pop_front(); // @37
                if (cur == target) { // @38
                    result[i] = value[cur]; // @39
                    break; // @40
                }
                for (int nxt = 0; nxt < n; ++nxt) { // @42
                    if (graph[cur][nxt] > 0.0 && value[nxt] == 0.0) { // @43
                        value[nxt] = value[cur] * graph[cur][nxt]; // @44
                        queue.push_back(nxt); // @45
                    }
                }
            }
        }
        return result; // @50
    }
};
%%
auto edges = in.words();
auto ratiosIn=in.words();
vector<double> ratios;
for(auto& termIn:ratiosIn){
    size_t usedIn=0;
    double valueIn=stod(termIn,&usedIn);
    in.check(usedIn==termIn.size(),"请用十进制小数输入比值。");
    ratios.push_back(valueIn);
}
auto queries = in.words();
in.check((1 <= int(ratios.size()) && int(ratios.size()) <= 8) && int(edges.size()) == 2 * int(ratios.size()), "等式的变量对数应与比值数相同，最多八组。"s);
in.check(int(queries.size()) % 2 == 0 && int(queries.size()) <= 20, "查询必须成对给出，最多十组。"s);
for (double valIn : ratios) {
    in.check(0.1 <= valIn && valIn <= 10.0, "比值在 0.1 至 10 之间。"s);
}
for (const auto& itemIn : edges) {
    in.check(1 <= int(itemIn.size()) && int(itemIn.size()) <= 8, "变量名为 1 至 8 个字母或数字。"s);
    for (char chIn : itemIn) {
        in.check('a' <= chIn && chIn <= 'z' || 'A' <= chIn && chIn <= 'Z' || '0' <= chIn && chIn <= '9', "变量名只含英文字母和数字。"s);
    }
}
for (const auto& itemIn : queries) {
    in.check(1 <= int(itemIn.size()) && int(itemIn.size()) <= 8, "变量名为 1 至 8 个字母或数字。"s);
    for (char chIn : itemIn) {
        in.check('a' <= chIn && chIn <= 'z' || 'A' <= chIn && chIn <= 'Z' || '0' <= chIn && chIn <= '9', "变量名只含英文字母和数字。"s);
    }
}
auto answersOut=s.calcEquation(edges, ratios, queries);
vector<string> outFmt;
for(double xOut:answersOut){
    ostringstream streamOut;
    streamOut << fixed << setprecision(6) << xOut;
    outFmt.push_back(streamOut.str());
}
return outFmt;
