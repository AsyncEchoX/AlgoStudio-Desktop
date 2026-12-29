class Solution {
public:
    vector<string> runSkiplist(vector<string>& ops) { // @5
        vector<string> out = vector<string>(); // @6
        vector<int> ordered = vector<int>(); // @7
        int i = 0; // @8
        while (i < int(ops.size())) { // @9
            string cmd = ops[i]; // @10
            int key = stoi(ops[i + 1]); // @11
            i += 2; // @12
            int left = 0; // @13
            int right = int(ordered.size()); // @14
            while (left < right) { // @15
                int mid = (left + right) / 2; // @16
                if (ordered[mid] < key) { // @17
                    left = mid + 1; // @18
                } else { // @19
                    right = mid; // @20
                }
            }
            if (cmd == "add"s) { // @23
                i += 1; // @24
                ordered.insert(ordered.begin() + left, key); // @25
            } else { // @26
                bool found = left < int(ordered.size()) && ordered[left] == key; // @27
                out.push_back(found ? "true"s : "false"s); // @28
                if (cmd == "erase"s && found) { // @29
                    ordered.erase(ordered.begin() + left); // @30
                }
            }
        }
        return out; // @34
    }
};
%%
auto ops = in.words();
in.check(int(ops.size()) <= 96, "最多 96 个词元。"s);
int kIn = 0;
int countIn = 0;
while (kIn < int(ops.size())) {
    string opIn = ops[kIn];
    in.check(opIn == "add"s || opIn == "search"s || opIn == "erase"s, "需要 add、search 或 erase。"s);
    in.check(kIn + 1 < int(ops.size()), "操作缺少整数值。"s);
    in.integer(ops[kIn + 1]);
    kIn += 2;
    if (opIn == "add"s) {
        in.check(kIn < int(ops.size()), "add 后应写入值和节点高度。"s);
        int heightIn = in.integer(ops[kIn]);
        in.check(1 <= heightIn && heightIn <= 6, "高度应为 1 至 6。"s);
        kIn += 1;
    }
    countIn += 1;
}
in.check(countIn <= 32, "最多 32 次操作。"s);
return s.runSkiplist(ops);
