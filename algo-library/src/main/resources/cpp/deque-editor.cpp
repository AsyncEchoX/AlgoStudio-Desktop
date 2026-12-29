class Solution {
public:
    vector<int> edit(const vector<int>& a, const vector<vector<string>>& ops) { // @5
        deque<int> q; // @6
        for (int x : a) { // @7
            q.push_back(x); // @8
        }
        for (int i = 0; i < int(ops.size()); ++i) { // @10
            const auto& op = ops[i]; // @11
            const string& cmd = op[0]; // @12
            bool write = cmd == "first" || cmd == "last"; // @13
            if (op.size() != (write ? 2U : 1U)) throw invalid_argument("arguments"); // @14
            if (write && q.size() == 64) throw invalid_argument("capacity"); // @15
            if (!write && q.empty()) throw invalid_argument("empty"); // @16
            if (cmd == "last") { // @17
                int value = stoi(op[1]); // @18
                q.push_back(value); // @19
            }
            else if (cmd == "first") { // @21
                int value = stoi(op[1]); // @22
                q.push_front(value); // @23
            }
            else if (cmd == "popfirst") { // @25
                int value = q.front(); // @26
                q.pop_front(); // @27
            }
            else if (cmd == "poplast") { // @29
                int value = q.back(); // @30
                q.pop_back(); // @31
            }
            else if (cmd == "front") { // @33
                int value = q.front(); // @34
            }
            else if (cmd == "back") { // @36
                int value = q.back(); // @37
            }
            else { // @39
                throw invalid_argument(cmd); // @40
            }
        }
        return vector<int>(q.begin(),q.end()); // @43
    }
};
%%
auto init = in.initial();
auto ops = in.operations();
for (const auto& op : ops) {
    for (size_t i = 1; i < op.size(); ++i) in.integer(op[i]);
}
return s.edit(init,ops);
