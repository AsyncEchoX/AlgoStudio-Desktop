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
        vector<int> parent = vector<int>(n); // @13
        vector<int> sizes = vector<int>(n); // @14
        vector<double> weight = vector<double>(n); // @15
        for (int i = 0; i < n; ++i) { // @16
            parent[i] = i; // @17
            sizes[i] = 1; // @18
            weight[i] = 1.0; // @19
        }
        for (int i = 0; i < int(ratios.size()); ++i) { // @21
            int x = ids[edges[2 * i]]; // @22
            int y = ids[edges[2 * i + 1]]; // @23
            int a = findRoot(x, parent, weight); // @24
            int b = findRoot(y, parent, weight); // @25
            if (a == b) { // @26
                continue; // @27
            }
            double ratio = ratios[i] * weight[y] / weight[x]; // @29
            if (sizes[a] <= sizes[b]) { // @30
                parent[a] = b; // @31
                weight[a] = ratio; // @32
                sizes[b] += sizes[a]; // @33
            } else { // @34
                parent[b] = a; // @35
                weight[b] = 1.0 / ratio; // @36
                sizes[a] += sizes[b]; // @37
            }
        }
        vector<double> result = vector<double>(int(queries.size()) / 2); // @40
        for (int i = 0; i < int(result.size()); ++i) { // @41
            string first = queries[2 * i]; // @42
            string second = queries[2 * i + 1]; // @43
            result[i] = -1.0; // @44
            if (ids.contains(first) && ids.contains(second)) { // @45
                int x = ids[first]; // @46
                int y = ids[second]; // @47
                int a = findRoot(x, parent, weight); // @48
                int b = findRoot(y, parent, weight); // @49
                if (a == b) { // @50
                    result[i] = weight[x] / weight[y]; // @51
                }
            }
        }
        return result; // @55
    }

    int findRoot(int x, vector<int>& parent, vector<double>& weight) { // @58
        if (parent[x] == x) { // @59
            return x; // @60
        }
        int prev = parent[x]; // @62
        int root = findRoot(prev, parent, weight); // @63
        weight[x] *= weight[prev]; // @64
        parent[x] = root; // @65
        return root; // @66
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
