class Solution {
public:
    string countOfAtoms(const string& formula) { // @5
        vector<string> symbols = vector<string>(); // @6
        vector<long long> amounts = vector<long long>(); // @7
        vector<int> stack = vector<int>(); // @8
        int i = 0; // @9
        while (i < int(formula.size())) { // @10
            if (formula[i] == '(') { // @11
                stack.push_back(int(symbols.size())); // @12
                i += 1; // @13
                continue; // @14
            }
            int start = i; // @16
            bool closing = formula[i] == ')'; // @17
            i += 1; // @18
            while (i < int(formula.size()) && ('a' <= formula[i] && formula[i] <= 'z')) { // @19
                i += 1; // @20
            }
            int end = i; // @22
            while (i < int(formula.size()) && ('0' <= formula[i] && formula[i] <= '9')) { // @23
                i += 1; // @24
            }
            int number = i > end ? stoi(formula.substr(end, i - end)) : 1; // @26
            if (closing) { // @27
                int pos = stack.back(); // @28
                stack.pop_back(); // @29
                for (int j = pos; j < int(amounts.size()); ++j) { // @30
                    amounts[j] *= number; // @31
                }
            } else { // @33
                symbols.push_back(formula.substr(start, end - start)); // @34
                amounts.push_back(static_cast<long long>(number)); // @35
            }
        }
        unordered_map<string, long long> counts = unordered_map<string, long long>(); // @38
        vector<string> names = vector<string>(); // @39
        for (int j = 0; j < int(symbols.size()); ++j) { // @40
            string name = symbols[j]; // @41
            if (!counts.contains(name)) { // @42
                names.push_back(name); // @43
            }
            counts[name] = (counts.contains(name) ? counts.at(name) : static_cast<long long>(0)) + amounts[j]; // @45
        }
        sort(names.begin(), names.end()); // @47
        string out = string(); // @48
        for (const auto& name : names) { // @49
            out.append(name); // @50
            if (counts[name] > 1) { // @51
                out.append(to_string(counts[name])); // @52
            }
        }
        return out; // @55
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
