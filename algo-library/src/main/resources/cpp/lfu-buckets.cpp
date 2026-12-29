class Solution {
public:
    vector<int> simulate(int cap, vector<vector<int>>& ops) { // @5
        unordered_map<int, int> values = unordered_map<int, int>(); // @6
        unordered_map<int, int> freq = unordered_map<int, int>(); // @7
        unordered_map<int, int> prev = unordered_map<int, int>(); // @8
        unordered_map<int, int> nxt = unordered_map<int, int>(); // @9
        unordered_map<int, int> first = unordered_map<int, int>(); // @10
        unordered_map<int, int> last = unordered_map<int, int>(); // @11
        int low = 0; // @12
        vector<int> ans = vector<int>(); // @13
        for (const auto& op : ops) { // @14
            int key = op[1]; // @15
            bool exists = values.contains(key); // @16
            if (op[0] == 0) { // @17
                ans.push_back((values.contains(key) ? values.at(key) : -1)); // @18
                if (!exists) { // @19
                    continue; // @20
                }
            }
            if (cap == 0) { // @23
                continue; // @24
            }
            int target = 1; // @26
            if (exists) { // @27
                int old = freq[key]; // @28
                unlink(key, old, prev, nxt, first, last); // @29
                target = old + 1; // @30
                if (old == low && !first.contains(old)) { // @31
                    low = target; // @32
                }
            } else { // @34
                if (int(values.size()) == cap) { // @35
                    int lost = first[low]; // @36
                    unlink(lost, low, prev, nxt, first, last); // @37
                    values.erase(lost); // @38
                    freq.erase(lost); // @39
                }
                low = 1; // @41
            }
            if (op[0] == 1) { // @43
                values[key] = op[2]; // @44
            }
            freq[key] = target; // @46
            int tail = (last.contains(target) ? last.at(target) : -1); // @47
            prev[key] = tail; // @48
            nxt[key] = -1; // @49
            if (tail == -1) { // @50
                first[target] = key; // @51
            } else { // @52
                nxt[tail] = key; // @53
            }
            last[target] = key; // @55
        }
        return ans; // @57
    }

    void unlink(int key, int level, unordered_map<int, int>& prev, unordered_map<int, int>& nxt, unordered_map<int, int>& first, unordered_map<int, int>& last) { // @60
        int a = prev[key]; // @61
        int b = nxt[key]; // @62
        if (a == -1) { // @63
            first[level] = b; // @64
        } else { // @65
            nxt[a] = b; // @66
        }
        if (b == -1) { // @68
            last[level] = a; // @69
        } else { // @70
            prev[b] = a; // @71
        }
        if (first[level] == -1) { // @73
            first.erase(level); // @74
            last.erase(level); // @75
        }
        prev.erase(key); // @77
        nxt.erase(key); // @78
        return; // @79
    }
};
%%
auto cap = in.num();
auto ops = in.grid();
in.check(0 <= cap && cap <= 12, "cap 取值为 0 至 12。"s);
in.check(int(ops.size()) <= 40, "最多四十个操作。"s);
for (const auto& op : ops) {
    in.check(int(op.size()) == 3 && (0 <= op[0] && op[0] <= 1) && op[1] >= 0 && op[2] >= 0 && (op[0] != 0 || op[2] == 0), "每行输入 1 k v 或 0 k 0，键值为非负整数。"s);
}
return s.simulate(cap, ops);
