struct ListNode { // @22 节点地址用来区分重复值
    int val; // @23
    ListNode* next = nullptr; // @24 后继指针默认为空
    explicit ListNode(int x) : val(x) {} // @25 用构造函数初始化节点值
};

class Solution {
    deque<ListNode> nodes; // 在尾部构造节点，已有地址保持有效，退出时统一释放内存
public:
    ListNode* detectCycle(ListNode* head) { // @5 找到入环节点，若无环则返回空指针
        ListNode *slow = head, *fast = head; // @6 一开始两个指针同站在表头
        while (fast && fast->next) { // @7 短路求值确保能安全读取两步
            slow = slow->next; // @8
            fast = fast->next->next; // @9
            if (slow == fast) { // @10 比较节点地址，重复值不会导致误判
                ListNode* p = head; // @11
                while (p != slow) { // @12
                    p = p->next; // @13
                    slow = slow->next; // @14
                }
                return p; // @16
            }
        }
        return nullptr; // @19 无环时不存在入口
    }

    ListNode* list(const vector<int>& a) { // @28 从输入尾部向前构造链表
        ListNode* head = nullptr; // @29 空数组对应空链表
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @30 逆序头插保持输入顺序
            ListNode* p = &nodes.emplace_back(a[i]); // @31 在双端队列中直接构造并取得稳定地址
            p->next = head; // @32
            head = p; // @33 将头指针 head 更新为刚接入的节点地址 p
        }
        return head; // @35
    }

    ListNode* cycle(const vector<int>& a, int pos) { // @38 先建立无环链表，再按位置补回边
        ListNode* head = list(a); // @39
        if (pos < 0) return head; // @40
        ListNode *entry = head, *tail = head; // @41 两个指针都从表头出发
        for (int i = 0; i < pos; ++i) entry = entry->next; // @42
        while (tail->next) tail = tail->next; // @43
        tail->next = entry; // @44 只连最后一条边，环中的节点由容器统一管理
        return head; // @45
    }

    int indexOf(ListNode* head, ListNode* entry) { // @48 把入口地址转成从头开始的下标
        if (!entry) return -1; // @49
        int i = 0; // @50
        while (head != entry) { head = head->next; ++i; } // @51
        return i; // @52
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 48, "链表最多演示 48 个节点");
int pos = in.range(in.num(), -1, int(a.size()) - 1);
auto h = s.cycle(a, pos);
return s.indexOf(h, s.detectCycle(h));
