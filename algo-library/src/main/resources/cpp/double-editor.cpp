class Solution {
    struct Node { // @5 节点地址稳定，可安全保留相邻指针
        int val; // @6
        Node* next = nullptr; // @7 新节点的正向链接先置空
        Node* prev = nullptr; // @8 新节点的反向链接也为空
        explicit Node(int x) : val(x) {} // @9
    };

    deque<Node> nodes; // 尾部追加保留已有地址，解除链接的节点在本轮演示结束时一起释放
    Node dummy{0}; // @12 头哨兵与当前对象同寿命
    Node tail{0}; // @13 尾哨兵也不存放有效数据
    int size = 0; // @14
    int command = 0; // @15
    int lastFound = -1; // @16

public:
    vector<int> edit(const vector<int>& initial, const vector<vector<string>>& operations) { // @18 建表并顺序执行命令
        nodes.clear(); // 若复用对象，先释放上一批节点
        size = 0; // @19
        command = 0; // @20
        lastFound = -1; // @21
        dummy.next = &tail; // @22 空表的第一条链接指向结束标记
        tail.prev = &dummy; // @23 空表中两个哨兵直接相连
        Node* last = &dummy; // @24
        for (int x : initial) { // @25
            Node* node = &nodes.emplace_back(x); // @26 在容器中构造新节点并取得地址
            node->next = &tail; // @27
            node->prev = last; // @28
            tail.prev = node; // @29
            last->next = node; // @30
            last = node; // @31
            ++size; // @32
        }
        for (const auto& op : operations) { // @34
            ++command; // @35
            const string& name = op.at(0); // @36
            if (name == "head" && op.size() == 2) { // @37
                insert(0, number(op[1])); // @38
            } else if (name == "tail" && op.size() == 2) { // @39
                insert(size, number(op[1])); // @40
            } else if (name == "insert" && op.size() == 3) { // @41
                int i = number(op[1]); // 先检查位置参数
                insert(i, number(op[2])); // @42
            } else if (name == "remove" && op.size() == 2) { // @43
                remove(number(op[1])); // @44
            } else if (name == "find" && op.size() == 2) { // @45
                lastFound = find(number(op[1])); // @46
            } else if (name == "reverse" && op.size() == 1) { // @47
                reverse(); // @48
            } else { // @49
                throw invalid_argument("第 " + to_string(command) + " 条操作格式错误，请检查操作名和参数个数。"); // @50
            }
        }
        vector<int> result; // @53
        for (Node* p = dummy.next; p != &tail; p = p->next) result.push_back(p->val); // @54
        return result; // @55
    }

private:
    int number(const string& s) { // @58 将参数严格解析为 int
        try { // @59
            size_t used = 0; // 记录已解析的字符个数
            int x = stoi(s, &used); // 遇到非整数或越界时抛出异常
            if (used != s.size()) throw invalid_argument("非法数字"); // 拒绝附加字符
            return x; // @60
        } catch (const exception&) { // @61 统一处理非法数字和数值越界
            throw invalid_argument("第 " + to_string(command) + " 条操作需要 32 位整数。"); // @62
        }
    }

    Node* before(int i) { // @66 定位下标 i 的前驱
        if (i > size / 2) { // @67
            Node* p = tail.prev; // @68
            for (int j = size; j > i; --j) { // @69
                p = p->prev; // @70
            }
            return p; // @72
        }
        Node* p = &dummy; // @74
        for (int j = 0; j < i; ++j) { // @75
            p = p->next; // @76
        }
        return p; // @78
    }

    void insert(int i, int value) { // @81 在位置 i 前接入新节点
        if (i < 0 || i > size) throw invalid_argument("第 " + to_string(command) + " 条操作的插入下标应在 0 至 " + to_string(size) + " 之间。"); // @82
        if (size >= 64) throw invalid_argument("第 " + to_string(command) + " 条操作会超过 64 项。"); // @83
        Node* left = before(i); // @84
        Node* right = left->next; // @85
        Node* node = &nodes.emplace_back(value); // @86 为新节点取得独立地址
        node->next = right; // @87
        node->prev = left; // @88
        left->next = node; // @89
        right->prev = node; // @90
        ++size; // @91
        return; // @92
    }

    void remove(int i) { // @95 摘下下标 i 的节点
        if (size == 0) throw invalid_argument("第 " + to_string(command) + " 条操作不能从空表删除节点。"); // @96
        if (i < 0 || i >= size) throw invalid_argument("第 " + to_string(command) + " 条操作的删除下标应在 0 至 " + to_string(size-1) + " 之间。"); // @97
        Node* left = before(i); // @98
        Node* victim = left->next; // @99
        Node* right = victim->next; // @100
        left->next = right; // @101
        right->prev = left; // @102
        victim->prev = nullptr; // @103 断开旧节点的反向链接
        victim->next = nullptr; // @104 移除旧节点保存的正向链接
        --size; // @105
        return; // @106
    }

    int find(int value) { // @109 查找第一个匹配位置
        Node* p = dummy.next; // @110
        for (int i = 0; p != &tail; ++i) { // @111
            if (p->val == value) { // @112
                return i; // @113
            }
            p = p->next; // @115
        }
        return -1; // @117
    }

    void reverse() { // @120 原地反转数据节点的链接
        Node* first = dummy.next; // @121
        Node* prev = &tail; // @122
        Node* cur = dummy.next; // @123
        while (cur != &tail) { // @124
            Node* next = cur->next; // @125
            cur->next = prev; // @126
            cur->prev = next; // @127
            prev = cur; // @128
            cur = next; // @129
        }
        dummy.next = prev; // @131
        if (prev != &tail) { // @132
            prev->prev = &dummy; // @133
        }
        tail.prev = first == &tail ? &dummy : first; // @135
        return; // @136
    }
};
%%
auto initial = in.initial();
auto operations = in.operations();
return s.edit(initial, operations);
