class Solution {
public:
    string countOfAtoms(const string& formula) { // @5
        unordered_map<string, long long> counts = unordered_map<string, long long>(); // @6
        vector<string> names = vector<string>(); // @7
        vector<long long> stack = vector<long long>(); // @8
        long long scale = 1LL; // @9
        int i = int(formula.size()); // @10
        while (i > 0) { // @11
            if (formula[i - 1] == '(') { // @12
                scale = stack.back(); // @13
                stack.pop_back(); // @14
                i -= 1; // @15
                continue; // @16
            }
            int end = i; // @18
            while (i > 0 && ('0' <= formula[i - 1] && formula[i - 1] <= '9')) { // @19
                i -= 1; // @20
            }
            int number = i < end ? stoi(formula.substr(i, end - i)) : 1; // @22
            if (formula[i - 1] == ')') { // @23
                stack.push_back(scale); // @24
                scale *= number; // @25
                i -= 1; // @26
            } else { // @27
                end = i; // @28
                while ('a' <= formula[i - 1] && formula[i - 1] <= 'z') { // @29
                    i -= 1; // @30
                }
                i -= 1; // @32
                string name = formula.substr(i, end - i); // @33
                if (!counts.contains(name)) { // @34
                    names.push_back(name); // @35
                }
                counts[name] = (counts.contains(name) ? counts.at(name) : static_cast<long long>(0)) + scale * number; // @37
            }
        }
        sort(names.begin(), names.end()); // @40
        string out = string(); // @41
        for (const auto& name : names) { // @42
            out.append(name); // @43
            if (counts[name] > 1) { // @44
                out.append(to_string(counts[name])); // @45
            }
        }
        return out; // @48
    }
};
%%
auto formula = in.line();
in.check(1 <= int(formula.size()) && int(formula.size()) <= 48, "formula 长度应在 1 到 48 之间。"s);
for (char symbol : formula) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
int idxIn = 0;
int depthIn = 0;
while (idxIn < int(formula.size())) {
    if (formula[idxIn] == '(') {
        depthIn += 1;
        idxIn += 1;
        in.check(depthIn <= 5 && idxIn < int(formula.size()) && formula[idxIn] != ')', "括号须非空且嵌套不超过五层。"s);
        continue;
    }
    if (formula[idxIn] == ')') {
        depthIn -= 1;
        in.check(depthIn >= 0, "请检查左右括号是否匹配。"s);
        idxIn += 1;
    } else {
        in.check('A' <= formula[idxIn] && formula[idxIn] <= 'Z', "元素符号要以大写字母开头。"s);
        idxIn += 1;
        while (idxIn < int(formula.size()) && ('a' <= formula[idxIn] && formula[idxIn] <= 'z')) {
            idxIn += 1;
        }
    }
    int startIn = idxIn;
    while (idxIn < int(formula.size()) && ('0' <= formula[idxIn] && formula[idxIn] <= '9')) {
        idxIn += 1;
    }
    if (idxIn > startIn) {
        in.check(idxIn - startIn <= 2 && formula[startIn] != '0' && stoi(formula.substr(startIn, idxIn - startIn)) >= 2, "显式倍数应为 2 至 99。"s);
    }
}
in.check(depthIn == 0, "请补齐右括号。"s);
return s.countOfAtoms(formula);
