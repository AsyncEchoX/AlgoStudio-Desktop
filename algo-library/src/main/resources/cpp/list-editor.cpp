class Solution {
    struct Node { // @5 节点地址稳定，可安全保留相邻指针
        int val; // @6
        Node* next = nullptr; // @7 新节点的正向链接先置空
        explicit Node(int x) : val(x) {} // @8
    };

    deque<Node> nodes; // 尾部追加保留已有地址，解除链接的节点在本轮演示结束时一起释放
    Node dummy{0}; // @11 头哨兵与当前对象同寿命
    int size = 0; // @12
    int command = 0; // @13
    int lastFound = -1; // @14

public:
    vector<int> edit(const vector<int>& initial, const vector<vector<string>>& operations) { // @16 建表并顺序执行命令
        nodes.clear(); // 若复用对象，先释放上一批节点
        size = 0; // @17
        command = 0; // @18
        lastFound = -1; // @19
        dummy.next = nullptr; // @20 空表的第一条链接指向结束标记
        Node* last = &dummy; // @21
        for (int x : initial) { // @22
            Node* node = &nodes.emplace_back(x); // @23 在容器中构造新节点并取得地址
            node->next = nullptr; // @24
            last->next = node; // @25
            last = node; // @26
            ++size; // @27
        }
        for (const auto& op : operations) { // @29
            ++command; // @30
            const string& name = op.at(0); // @31
            if (name == "head" && op.size() == 2) { // @32
                insert(0, number(op[1])); // @33
            } else if (name == "tail" && op.size() == 2) { // @34
                insert(size, number(op[1])); // @35
            } else if (name == "insert" && op.size() == 3) { // @36
                int i = number(op[1]); // 先检查位置参数
                insert(i, number(op[2])); // @37
            } else if (name == "remove" && op.size() == 2) { // @38
                remove(number(op[1])); // @39
            } else if (name == "find" && op.size() == 2) { // @40
                lastFound = find(number(op[1])); // @41
            } else if (name == "reverse" && op.size() == 1) { // @42
                reverse(); // @43
            } else { // @44
                throw invalid_argument("第 " + to_string(command) + " 条操作格式错误，请检查操作名和参数个数。"); // @45
            }
        }
        vector<int> result; // @48
        for (Node* p = dummy.next; p != nullptr; p = p->next) result.push_back(p->val); // @49
        return result; // @50
    }

private:
    int number(const string& s) { // @53 将参数严格解析为 int
        try { // @54
            size_t used = 0; // 记录已解析的字符个数
            int x = stoi(s, &used); // 遇到非整数或越界时抛出异常
            if (used != s.size()) throw invalid_argument("非法数字"); // 拒绝附加字符
            return x; // @55
        } catch (const exception&) { // @56 统一处理非法数字和数值越界
            throw invalid_argument("第 " + to_string(command) + " 条操作需要 32 位整数。"); // @57
        }
    }

    Node* before(int i) { // @61 定位下标 i 的前驱
        Node* p = &dummy; // @62
        for (int j = 0; j < i; ++j) { // @63
            p = p->next; // @64
        }
        return p; // @66
    }

    void insert(int i, int value) { // @69 在位置 i 前接入新节点
        if (i < 0 || i > size) throw invalid_argument("第 " + to_string(command) + " 条操作的插入下标应在 0 至 " + to_string(size) + " 之间。"); // @70
        if (size >= 64) throw invalid_argument("第 " + to_string(command) + " 条操作会超过 64 项。"); // @71
        Node* left = before(i); // @72
        Node* right = left->next; // @73
        Node* node = &nodes.emplace_back(value); // @74 为新节点取得独立地址
        node->next = right; // @75
        left->next = node; // @76
        ++size; // @77
        return; // @78
    }

    void remove(int i) { // @81 摘下下标 i 的节点
        if (size == 0) throw invalid_argument("第 " + to_string(command) + " 条操作不能从空表删除节点。"); // @82
        if (i < 0 || i >= size) throw invalid_argument("第 " + to_string(command) + " 条操作的删除下标应在 0 至 " + to_string(size-1) + " 之间。"); // @83
        Node* left = before(i); // @84
        Node* victim = left->next; // @85
        Node* right = victim->next; // @86
        left->next = right; // @87
        victim->next = nullptr; // @88 移除旧节点保存的正向链接
        --size; // @89
        return; // @90
    }

    int find(int value) { // @93 查找第一个匹配位置
        Node* p = dummy.next; // @94
        for (int i = 0; p != nullptr; ++i) { // @95
            if (p->val == value) { // @96
                return i; // @97
            }
            p = p->next; // @99
        }
        return -1; // @101
    }

    void reverse() { // @104 原地反转数据节点的链接
        Node* prev = nullptr; // @105
        Node* cur = dummy.next; // @106
        while (cur != nullptr) { // @107
            Node* next = cur->next; // @108
            cur->next = prev; // @109
            prev = cur; // @110
            cur = next; // @111
        }
        dummy.next = prev; // @113
        return; // @114
    }
};
%%
auto initial = in.initial();
auto operations = in.operations();
return s.edit(initial, operations);
