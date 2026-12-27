class Solution {
    struct Node { // @5 用独占所有权表示同一桶内的后继链
        int key, value; // @6
        unique_ptr<Node> next; // @7
        Node(int k = 0, int v = 0) : key(k), value(v) {} // @8
    };

    array<Node, 5> buckets; // @11 各元素本身就是哨兵
    int size = 0; // @12
public:
    vector<vector<int>> edit(const vector<int>& initial, const vector<vector<string>>& ops) { // @14
        if (initial.size() % 2 != 0 || initial.size() > 128) throw invalid_argument("初始数据应为至多 64 对键值"); // @15
        size = 0; // @16
        for (int b = 0; b < int(buckets.size()); ++b) { // @17
            buckets[b].next.reset(); // @18 清空每条链，保留桶内哨兵
        }
        for (int i = 0; i < int(initial.size()); i += 2) { // @20
            apply("put", initial[i], initial[i + 1]); // @21
        }
        for (int i = 0; i < int(ops.size()); ++i) { // @23
            const auto& op = ops[i]; // @24
            const string& cmd = op[0]; // @25
            bool put = cmd == "put"; // @26
            if (!put && cmd != "get" && cmd != "remove") throw invalid_argument("仅支持 put、get、remove"); // @27
            if (op.size() != (put ? 3U : 2U)) throw invalid_argument("请检查键和值的个数"); // @28
            int key = number(op[1]); // @29
            int value = put ? number(op[2]) : 0; // @30
            optional<int> result = apply(cmd, key, value); // @31
        }
        vector<vector<int>> rows; // @33
        for (const Node& head : buckets) { // @34
            for (Node* p = head.next.get(); p != nullptr; p = p->next.get()) { // @35
                rows.push_back({p->key, p->value}); // @36
            }
        }
        sort(rows.begin(), rows.end()); // @39 每个键唯一，二元组字典序等价于按键升序
        return rows; // @40
    }

private:
    optional<int> apply(const string& cmd, int key, int value) { // @43
        int b = (key % 5 + 5) % 5; // @44 先取余再加 5，避免直接对极端键做加法
        Node* prev = &buckets[b]; // @45
        Node* p = prev->next.get(); // @46
        while (p != nullptr) { // @47
            if (p->key == key) break; // @48
            prev = p; // @49
            p = prev->next.get(); // @50
        }
        if (cmd == "put") { // @52
            if (p == nullptr) { // @53
                if (size >= 64) throw invalid_argument("同时最多保留 64 个不同的键"); // @54
                auto created = make_unique<Node>(key, value); // @55 在接入前由局部指针持有新节点
                p = created.get(); // 观察新节点地址，所有权暂不改变
                prev->next = move(created); // @56 前驱接管新节点
                ++size; // @57
            } else { // @58
                p->value = value; // @59
            }
            return value; // @61
        }
        if (p == nullptr) { // @63
            return nullopt; // @64 未找到，无须保留特殊整数作为标记
        }
        int old = p->value; // @66
        if (cmd == "remove") { // @67
            auto victim = move(prev->next); // 先把待删除节点的所有权移到局部指针，后继仍然有效
            prev->next = move(victim->next); // @68 前驱接管后缀，退出此块时只释放目标节点
            --size; // @69
        }
        return old; // @71
    }

    int number(const string& text) { // 检查参数是否为完整的带符号整数
        size_t end = 0; // 记录转换停止处
        int value = stoi(text, &end); // 超出整数范围时会抛出异常
        if (end != text.size()) throw invalid_argument("请填写整数参数"); // 禁止尾部残留字符
        return value; // 得到合法键或值
    }
};
%%
string first = in.line();
auto begin = first.find_first_not_of(" \t");
bool empty = begin != string::npos && first[begin] == '-' && first.find_last_not_of(" \t") == begin;
auto initial = empty ? vector<int>{} : in.numbers(first);
auto ops = in.operations();
return s.edit(initial, ops);
