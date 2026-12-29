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
            bool write = cmd == "offer"; // @13
            if (op.size() != (write ? 2U : 1U)) throw invalid_argument("arguments"); // @14
            if (write && q.size() == 64) throw invalid_argument("capacity"); // @15
            if (!write && q.empty()) throw invalid_argument("empty"); // @16
            if (cmd == "offer") { // @17
                int value = stoi(op[1]); // @18
                q.push_back(value); // @19
            }
            else if (cmd == "poll") { // @21
                int value = q.front(); // @22
                q.pop_front(); // @23
            }
            else if (cmd == "peek") { // @25
                int value = q.front(); // @26
            }
            else { // @28
                throw invalid_argument(cmd); // @29
            }
        }
        return vector<int>(q.begin(),q.end()); // @32
    }
};
%%
auto init = in.initial();
auto ops = in.operations();
for (const auto& op : ops) {
    for (size_t i = 1; i < op.size(); ++i) in.integer(op[i]);
}
return s.edit(init,ops);
