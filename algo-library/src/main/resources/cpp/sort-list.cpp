struct ListNode { // @44 节点地址用来区分重复值
    int val; // @45
    ListNode* next = nullptr; // @46 后继指针默认为空
    explicit ListNode(int x) : val(x) {} // @47 用构造函数初始化节点值
};

class Solution {
    deque<ListNode> nodes; // 在尾部构造节点，已有地址保持有效，退出时统一释放内存
public:
    ListNode* sortList(ListNode* head) { // @5 自底向上归并，重复利用输入节点
        ListNode dummy(0); // @6 哨兵在栈上，保存每一轮的新表头
        dummy.next = head; // @7
        int n = 0; // @8
        for (ListNode* p = head; p; p = p->next) { // @9
            ++n; // @10
        }
        for (int size = 1; size < n; size *= 2) { // @12
            ListNode *rest = dummy.next, *tail = &dummy; // @13
            while (rest) { // @14
                ListNode* a = rest; // @15
                ListNode* b = cut(a, size); // @16
                rest = cut(b, size); // @17
                while (a || b) { // @18
                    if (!b || (a && a->val <= b->val)) { // @19
                        tail->next = a; // @20
                        a = a->next; // @21
                    } else { // @22
                        tail->next = b; // @23
                        b = b->next; // @24
                    }
                    tail = tail->next; // @26
                }
                tail->next = rest; // @28
            }
        }
        return dummy.next; // @31
    }

    ListNode* cut(ListNode* p, int count) { // @34 切下至多 count 项，返回后缀入口
        if (!p) { // @35
            return nullptr; // @36
        }
        for (int i = 1; i < count && p->next; ++i) p = p->next; // @38
        ListNode* next = p->next; // @39
        p->next = nullptr; // @40 断开当前段与后缀
        return next; // @41
    }

    ListNode* list(const vector<int>& a) { // @50 从输入尾部向前构造链表
        ListNode* head = nullptr; // @51 空数组对应空链表
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @52 逆序头插保持输入顺序
            ListNode* p = &nodes.emplace_back(a[i]); // @53 在双端队列中直接构造并取得稳定地址
            p->next = head; // @54
            head = p; // @55 将头指针 head 更新为刚接入的节点地址 p
        }
        return head; // @57
    }

    vector<int> values(ListNode* head) { // @60 只在无环结果上沿 next 读值
        vector<int> out; // @61
        for (ListNode* p = head; p; p = p->next) out.push_back(p->val); // @62
        return out; // @63
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 48, "链表最多演示 48 个节点");
return s.values(s.sortList(s.list(a)));
